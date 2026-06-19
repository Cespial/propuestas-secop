export const meta = {
  name: 'redaccion-paralela',
  description: 'Flota de redactores por afinidad tematica: cada seccion se redacta en su propio archivo HTML y pasa auto-QA, sin conflictos de escritura',
  phases: [{ title: 'Redaccion' }, { title: 'QA seccion' }],
}

// args esperado:
// {
//   workspace, htmlMaestro (ruta absoluta), cssClasses (string),
//   cifrasCanonicas (string), tesis (string),
//   secciones: [ { id: "s05-objeto", titulo, brief, insumos: ["ruta1", ...] }, ... ]
// }
// Las cifras canonicas y los datos del proponente provienen del roster
// (references/roster/<empresa>.md, una ficha por empresa del proponente que
// recomendo pp-proponente) y de perfiles-equipo.template.md.
// Cada redactor escribe workspace/04-propuesta/sections/<id>.html (SOLO inner HTML).
// Pipeline: redactar -> QA de seccion (en cuanto termina, sin esperar a las demas).

const ws = args?.workspace || '.'
const html = args?.htmlMaestro || `${ws}/04-propuesta/Propuesta.html`
const css = args?.cssClasses ||
  '.lead, .callout, .callout.evidence, .callout.tech, .kpi-row/.kpi, .cols-2/.cols-3, .tag (warn/ok/tech), .signature (.name/.role), .diagram-placeholder, .page-dark'
const cifras = args?.cifrasCanonicas || '[VERIFICAR: pasar cifras canonicas del roster del proponente]'
const tesis = args?.tesis || '[VERIFICAR: pasar tesis vinculante]'
const secciones = args?.secciones || []
const REF = '/Users/cristianespinal/.claude/plugins-dev/propuestas-secop/references'

if (!secciones.length) {
  log('Sin secciones — nada que redactar. Pasa args.secciones.')
  return { secciones: [] }
}

log(`Redactando ${secciones.length} secciones (pipeline redactar->QA)`)

const results = await pipeline(
  secciones,
  // Stage 1 — redactar
  (s) => agent(
    `Eres editor senior/metodologo. Redactas UNA seccion del documento tecnico de una propuesta SECOP II.\n\n` +
    `Seccion: id="${s.id}" — ${s.titulo}\n` +
    `Tesis vinculante del documento (max 8 palabras): ${tesis}\n` +
    `Cifras canonicas (USALAS EXACTAS, no inventes otras): ${cifras}\n\n` +
    `Datos del proponente: tomar del roster (${REF}/roster/<empresa>.md, la ficha de la empresa que recomendo pp-proponente) y de ${REF}/perfiles-equipo.template.md. ` +
    `Si la figura es consorcio o union temporal, integra las fichas de las empresas del roster involucradas.\n\n` +
    `LEE ANTES de escribir:\n- El esqueleto HTML maestro: ${html} (para que tus headers coincidan)\n` +
    `- Estilo obligatorio: ${REF}/estilo.md\n` +
    (s.insumos?.length ? `- Insumos canonicos: ${s.insumos.join(', ')}\n` : '') +
    `\nCLASES CSS DISPONIBLES (no inventes otras): ${css}\n\n` +
    `CONTENIDO ESPECIFICO:\n${s.brief}\n\n` +
    `REGLAS: la seccion abre con .lead (tesis local) y cierra con .callout.evidence (aporte). ` +
    `Primera persona plural, frases cortas, sin frases vacias ni anglicismos ni nombres de competidores. ` +
    `Usa solo las capacidades del proponente seleccionado documentadas en el roster; no inventes datos de la(s) empresa(s). ` +
    `Lo no confirmado va [VERIFICAR] con tag visible.\n\n` +
    `Escribe con Write SOLO el inner HTML (sin tags <section>) en: ${ws}/04-propuesta/sections/${s.id}.html\n` +
    `Devuelve: ruta + 1 linea de la tesis local usada.`,
    { label: `redactar:${s.id}`, phase: 'Redaccion', agentType: 'redactor-tecnico' }
  ),
  // Stage 2 — QA de seccion (corre apenas la seccion termina)
  (_prev, s) => agent(
    `QA de una seccion HTML de propuesta SECOP II. Archivo: ${ws}/04-propuesta/sections/${s.id}.html\n` +
    `Verifica contra ${REF}/estilo.md: voz primera persona plural, sin frases vacias/anglicismos/competidores, ` +
    `cifras coherentes con las canonicas (${cifras}), coherencia con los datos del proponente del roster (${REF}/roster/<empresa>.md), ` +
    `abre con .lead y cierra con .callout.evidence, ` +
    `clases CSS validas (${css}). Si hay defectos, CORRIGELOS en el archivo con Edit. ` +
    `Devuelve: OK o lista de correcciones aplicadas + [VERIFICAR] detectados.`,
    { label: `qa:${s.id}`, phase: 'QA seccion', agentType: 'editor-jefe' }
  )
)

return {
  total: secciones.length,
  ok: results.filter(Boolean).length,
  secciones: results.filter(Boolean),
}
