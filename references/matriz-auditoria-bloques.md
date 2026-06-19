# KB — Bloques de la matriz de auditoría

> Lo consume `pp-matriz`. La matriz de auditoría mapea 100-150 dimensiones contra el
> estado real ANTES de redactar. Por dimensión: estado · brecha · impacto · prioridad
> (P0/P1/P2) · owner · plan de cierre. Fuente: PLAYBOOK §10.
> Los datos del proponente se toman del roster (`references/roster/<empresa>.md`) y de
> `perfiles-equipo.template.md`, para la empresa o figura (proponente único / consorcio /
> unión temporal) que recomendó `pp-proponente`.

| Bloque | Dimensiones típicas |
|---|---|
| A · Pliego y normativa | Pliego oficial · Anexo Técnico · Adendas · Minuta · Formatos oficiales · Criterios de evaluación |
| B · Marco institucional cliente | Modelo del cliente · Plan estratégico vigente · Acuerdos normativos · Sistema de calidad · Decisor |
| C · Aliado IES | Resoluciones MEN · Facultad · Grupos investigación · EEFF · RUP · Experiencia previa |
| D · Proponente seleccionado | RUP · Stack técnico · CVs · Capacidades del proponente · Gobernanza |
| E · Equipo mínimo | Por cada rol: candidato, pregrado, posgrado, experiencia, certificaciones |
| F · Experiencia habilitante | Contratos por UNSPSC con certificaciones |
| G · Indicadores financieros | Liquidez · Endeudamiento · Capital de trabajo · EEFF · Revisor fiscal |
| H · Metodología | Framework · instrumentos · validación · análisis |
| I · Diseño del producto | Comparativo · malla · syllabus · mockup · arquitectura |
| J · Sistema de calidad | Mapa procesos · Procedimientos · Plantillas · Indicadores |
| K · Inteligencia competitiva | Adjudicaciones históricas · Perfil competidores · Decisor · Argumentario |
| L · Documento técnico | Índice · Tesis · Voz · Diseño visual · QA |
| M · Anexos y soportes | 25-30 anexos AX-NN |
| N · Cronograma interno | Calendario día a día · Dependencias |
| O · Riesgos | Matriz 5×5 con mitigación |
| P · Criterios de evaluación | Factor · puntaje · evidencia |

## Cuadro de mando

La matriz cierra con conteo: `[OK]` / `[~]` parcial / `[X]` faltante / bloqueantes P0.
Semáforo global verde/amarillo/rojo. Los P0 abiertos se escalan a `00-estado/ESTADO.md`.

## Matriz de cumplimiento (entregable Excel)

Distinta de la de auditoría (interna). La de cumplimiento es cliente-facing y mapea
**cada requisito explícito del pliego** → sección de la propuesta que lo cubre + evidencia/anexo.
Generador de ejemplo (multi-hoja openpyxl): `templates/generar_matriz_cumplimiento.template.py`
(sin datos de empresa hardcodeados — se parametriza con el roster del proponente elegido).
Hojas típicas: jurídicos · financieros · experiencia · IES/acreditaciones · equipo mínimo ·
equipo adicional (puntaje) · documento técnico · anexos · cronograma · riesgos · criterios.
