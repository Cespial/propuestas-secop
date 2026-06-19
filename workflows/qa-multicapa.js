export const meta = {
  name: 'qa-multicapa',
  description: 'Corre las capas de QA automatizables del PLAYBOOK §6 sobre el documento ensamblado y reporta las capas que requieren accion humana',
  phases: [{ title: 'QA automatizable' }],
}

// args esperado: { workspace, documento (ruta), pliego? (ruta carpeta) }
// Capas PLAYBOOK §6:
//  1 auto-revision (redactor), 2 par tecnico (humano area), 3 editor jefe (agente),
//  4 cumplimiento (agente vs matriz), 5 legal (humano), 6 visual (agente/pdf-deliverable),
//  7 aprobacion rep. legal (humano).
// Este workflow automatiza 1,3,4,6; marca 2,5,7 como accion humana requerida.

const ws = args?.workspace || '.'
const doc = args?.documento || `${ws}/04-propuesta/Propuesta.html`
const REF = '/Users/cristianespinal/.claude/plugins-dev/propuestas-secop/references'

const LAYER_SCHEMA = {
  type: 'object',
  properties: {
    capa: { type: 'string' },
    semaforo: { type: 'string', enum: ['verde', 'amarillo', 'rojo'] },
    hallazgos: { type: 'array', items: { type: 'string' } },
    p0: { type: 'array', items: { type: 'string' } },
  },
  required: ['capa', 'semaforo'],
}

phase('QA automatizable')

const capas = [
  {
    key: 'capa1-completitud',
    agentType: undefined,
    prompt: `QA Capa 1 (auto-revision) sobre ${doc} y ${ws}/04-propuesta/sections/. ` +
      `Verifica completitud: ninguna seccion con placeholder [REDACTAR:...] sin resolver, citas presentes, ` +
      `cada seccion abre con .lead y cierra con .callout.evidence. Lista huecos.`,
  },
  {
    key: 'capa3-editor-jefe',
    agentType: 'editor-jefe',
    prompt: `QA Capa 3 (editor jefe) sobre ${doc}. Coherencia de cifras canonicas, voz primera persona plural, ` +
      `palabras prohibidas y frases vacias (${REF}/estilo.md), estructura y tesis, inventario [VERIFICAR] por dueno.`,
  },
  {
    key: 'capa4-cumplimiento',
    agentType: undefined,
    prompt: `QA Capa 4 (cumplimiento) sobre ${doc}. Lee la matriz de cumplimiento en ${ws}/03-matriz/ y verifica ` +
      `que CADA requisito del pliego este cubierto por una seccion de la propuesta. Lista los requisitos sin cobertura (gap).`,
  },
  {
    key: 'capa6-visual',
    agentType: undefined,
    prompt: `QA Capa 6 (visual) sobre ${doc}. Revisa paleta y tipografia consistentes, foliacion, tablas sin overflow, ` +
      `diagramas inyectados (sin .diagram-placeholder vacios), imagenes. Nota: el QA visual pagina-por-pagina del PDF ` +
      `lo hace la skill pdf-deliverable; aqui valida el HTML fuente.`,
  },
]

const resultados = await parallel(
  capas.map(c => () => agent(c.prompt, {
    label: c.key, phase: 'QA automatizable', agentType: c.agentType, schema: LAYER_SCHEMA,
  }))
)

const automatizadas = resultados.filter(Boolean)
const rojo = automatizadas.some(r => r.semaforo === 'rojo')
const amarillo = automatizadas.some(r => r.semaforo === 'amarillo')

return {
  semaforo_global: rojo ? 'rojo' : amarillo ? 'amarillo' : 'verde',
  capas_automatizadas: automatizadas,
  capas_humanas_requeridas: [
    'Capa 2 · Par tecnico — especialista del area (juridico/pedagogico/metodologico/tecnologico)',
    'Capa 5 · Legal — abogado: manifestaciones, inadmisibilidades, listas restrictivas',
    'Capa 7 · Aprobacion — representante legal del proponente: firma, sello, autorizacion de envio',
  ],
  p0_consolidados: automatizadas.flatMap(r => r.p0 || []),
}
