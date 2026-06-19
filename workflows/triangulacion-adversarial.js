export const meta = {
  name: 'triangulacion-adversarial',
  description: 'Triangula datos y conclusiones: cada afirmacion enfrenta a N escepticos independientes que intentan refutarla; verdicto por mayoria',
  phases: [{ title: 'Extraccion' }, { title: 'Refutacion' }],
}

// args esperado:
// {
//   workspace, documento (ruta del HTML/MD ensamblado),
//   votos (default 3),
//   afirmaciones?: [ { claim, fuente } ]   // si no se pasan, un agente las extrae del documento
// }
// Salida: tabla afirmacion | fuente | verdicto | evidencia | accion -> el caller la guarda en 16_TRIANGULACION.md

const ws = args?.workspace || '.'
const doc = args?.documento || `${ws}/04-propuesta/Propuesta.html`
const votos = args?.votos || 3
const REF = '/Users/cristianespinal/.claude/plugins-dev/propuestas-secop/references'

const VERDICT_SCHEMA = {
  type: 'object',
  properties: {
    claim: { type: 'string' },
    refutada: { type: 'boolean', description: 'true si no se pudo confirmar contra fuente trazable' },
    verdicto: { type: 'string', enum: ['confirmada', 'refutada', 'VERIFICAR'] },
    evidencia: { type: 'string' },
    fuente_verificada: { type: 'string' },
    accion: { type: 'string' },
  },
  required: ['claim', 'refutada', 'verdicto', 'evidencia'],
}

const CLAIMS_SCHEMA = {
  type: 'object',
  properties: {
    afirmaciones: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          claim: { type: 'string' },
          tipo: { type: 'string', enum: ['dato', 'conclusion'] },
          fuente: { type: 'string' },
        },
        required: ['claim', 'tipo'],
      },
    },
  },
  required: ['afirmaciones'],
}

// Fase 1 — extraer afirmaciones (si no se pasaron)
phase('Extraccion')
let afirmaciones = args?.afirmaciones
if (!afirmaciones?.length) {
  log('Extrayendo afirmaciones cuantitativas y conclusiones del documento')
  const extracted = await agent(
    `Lee el documento ensamblado: ${doc} (y las secciones en ${ws}/04-propuesta/sections/ si existen).\n` +
    `Extrae TODA afirmacion cuantitativa (cifras, fechas, montos, SMMLV, porcentajes, metricas de capacidad, ` +
    `citas normativas) y TODA conclusion estrategica (tesis, ejes diferenciadores, afirmaciones de capacidad del proponente). ` +
    `Para cada una anota la fuente declarada si la hay. Devuelve la lista estructurada.`,
    { label: 'extraer-afirmaciones', phase: 'Extraccion', schema: CLAIMS_SCHEMA }
  )
  afirmaciones = extracted?.afirmaciones || []
}
log(`${afirmaciones.length} afirmaciones a triangular con ${votos} escepticos c/u`)

// Fase 2 — N escepticos por afirmacion, verdicto por mayoria
phase('Refutacion')
const triangulado = await parallel(
  afirmaciones.map(a => () =>
    parallel(
      Array.from({ length: votos }, (_, i) => () => agent(
        `Eres un verificador esceptico. Tu trabajo es REFUTAR esta afirmacion, no confirmarla.\n` +
        `Afirmacion: "${a.claim}"\n` +
        `Fuente declarada: ${a.fuente || '(ninguna)'}\n` +
        `Fuentes para verificar: dossiers en ${ws}/02-investigacion/, pliego en ${ws}/01-pliego/, ` +
        `y KB del roster ${REF}/roster/ (ficha por empresa del proponente seleccionado).\n` +
        `Default esceptico: si NO puedes confirmarla con evidencia trazable, el verdicto es "refutada" o "VERIFICAR", nunca "confirmada".`,
        { label: `refutar:${i + 1}`, phase: 'Refutacion', agentType: 'triangulador', schema: VERDICT_SCHEMA }
      ))
    ).then(vs => {
      const valid = vs.filter(Boolean)
      const refutadas = valid.filter(v => v.refutada).length
      const veredicto = refutadas > valid.length / 2
        ? 'refutada'
        : valid.some(v => v.verdicto === 'VERIFICAR') ? 'VERIFICAR' : 'confirmada'
      return {
        claim: a.claim,
        tipo: a.tipo,
        fuente: a.fuente,
        veredicto,
        votos_refuta: refutadas,
        votos_total: valid.length,
        evidencia: valid.map(v => v.evidencia).filter(Boolean).slice(0, 2),
        accion: valid.map(v => v.accion).filter(Boolean)[0] || '',
      }
    })
  )
)

const res = triangulado.filter(Boolean)
return {
  total: res.length,
  confirmadas: res.filter(r => r.veredicto === 'confirmada').length,
  refutadas: res.filter(r => r.veredicto === 'refutada').length,
  verificar: res.filter(r => r.veredicto === 'VERIFICAR').length,
  detalle: res,
}
