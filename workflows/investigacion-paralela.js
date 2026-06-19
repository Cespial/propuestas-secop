export const meta = {
  name: 'investigacion-paralela',
  description: 'Fan-out de investigacion por dimensiones de una convocatoria: un subagente por dimension, cada uno produce un dossier citado',
  phases: [{ title: 'Investigacion' }],
}

// args esperado:
// {
//   workspace: "/ruta/al/proceso",
//   empresa: "<empresa del roster recomendada por pp-proponente>",  // opcional
//   dimensiones: [
//     { key, titulo, prompt, outFile, agentType?, model? },
//     ...
//   ]
// }
// Cada dimension produce workspace/02-investigacion/<outFile> (300-900 lineas, fuentes citadas).

const ws = args?.workspace || '.'
const empresa = args?.empresa || ''
const dims = args?.dimensiones || []

if (!dims.length) {
  log('Sin dimensiones — nada que investigar. Pasa args.dimensiones.')
  return { dossiers: [] }
}

phase('Investigacion')
log(`Lanzando ${dims.length} dimensiones en paralelo`)

const ESTILO = `Reglas: dossier de 300-900 lineas en Markdown, en espanol, estilo sobrio (frases cortas, bullets, sin emojis). CITA todas las fuentes (URL absoluta + fecha de consulta). Marca hipotesis explicitamente. Lo no confirmado va con [VERIFICAR]. No nombres competidores en lenguaje que pueda filtrarse a la propuesta.`

const fichaRoster = empresa
  ? `/Users/cristianespinal/.claude/plugins-dev/propuestas-secop/references/roster/${empresa}.md`
  : `/Users/cristianespinal/.claude/plugins-dev/propuestas-secop/references/roster/ (ficha del proponente que recomendo pp-proponente)`

const results = await parallel(
  dims.map(d => () => agent(
    `Eres un investigador de la dimension "${d.titulo || d.key}" de una convocatoria publica SECOP II.\n` +
    `Workspace del proceso: ${ws}\n` +
    `Lee primero (si existen): ${ws}/02-investigacion/00_ANALISIS_ESTRATEGICO.md y ${ws}/01-pliego/.\n` +
    `Tambien el KB del proponente seleccionado: ${fichaRoster}\n` +
    `y la plantilla de ficha de capacidades: /Users/cristianespinal/.claude/plugins-dev/propuestas-secop/references/ficha-empresa.template.md\n` +
    `e inventario de perfiles: /Users/cristianespinal/.claude/plugins-dev/propuestas-secop/references/perfiles-equipo.template.md\n\n` +
    `MISION:\n${d.prompt}\n\n${ESTILO}\n\n` +
    `Escribe el dossier con Write en: ${ws}/02-investigacion/${d.outFile}\n` +
    `Devuelve solo: ruta escrita + 3 hallazgos clave + numero de fuentes citadas.`,
    { label: d.key, phase: 'Investigacion', agentType: d.agentType, model: d.model }
  ))
)

return {
  dossiers: results.filter(Boolean),
  total: dims.length,
  ok: results.filter(Boolean).length,
}
