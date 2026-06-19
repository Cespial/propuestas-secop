# KB — Catálogo de anexos y formatos (SECOP II)

> Lo consume `pp-anexos`. Lista los documentos formales recurrentes en una propuesta pública,
> cuáles requieren firma humana, y dónde hay exemplars reales reutilizables. La lista EXACTA
> y los formatos OFICIALES siempre los manda el pliego: si el pliego trae un formato, se usa ese
> (no inventar uno propio — es causal de rechazo no suscribir el formato oficial).

## 1. Regla

- Si el pliego adjunta un **formato oficial**, diligenciarlo y suscribirlo. No reemplazarlo.
- Solo cuando el pliego NO trae formato, generar uno propio desde estos templates.
- Datos del proponente: tomar del roster (`references/roster/<empresa>.md`) y de `perfiles-equipo.template.md`. Cero invención. Usar la empresa o figura (proponente único / consorcio / unión temporal) que recomendó `pp-proponente`.
- Los que requieren firma del representante legal van a `05-anexos/firmar/` con nota de acción humana.

## 2. Documentos recurrentes (marcar [firma] los que requieren rúbrica)

| Anexo | Qué es | Firma | Datos clave |
|---|---|---|---|
| Carta de presentación de la oferta | Manifiesta interés y acepta condiciones; contiene la tesis | [firma] rep. legal | proponente, proceso, vigencia de la oferta |
| Documento de conformación de consorcio/UT | Constituye la figura, % de participación, representante | [firma] todos los reps. legales | NITs, % participación, designación de representante |
| Carta de aval / intención del aliado (IES) | Compromiso del aliado | [firma] directivo del aliado | objeto, alcance del aval |
| Manifestación de no estar incurso en inhabilidades e incompatibilidades | Declaración juramentada | [firma] rep. legal | referencia normativa (Ley 80 art. 8) |
| Compromiso anticorrupción / pacto de transparencia | Declaración | [firma] rep. legal | — |
| Manifestación SARLAFT / listas restrictivas (OFAC/ONU) | Declaración | [firma] rep. legal | — |
| Certificación de pago de seguridad social y parafiscales | Soporte de cumplimiento | [firma] rep. legal o revisor fiscal | últimos 6 meses (típico) |
| Autorización del órgano directivo para presentar | Acta de junta/asamblea | [firma] secretario/junta | cuantía autorizada |
| Carta de compromiso del equipo de trabajo | Cada perfil se compromete a la dedicación | [firma] cada profesional | rol, dedicación |
| Formato de experiencia / relación de contratos | Lista contratos que acreditan experiencia | [firma] rep. legal | nº contrato, objeto, valor SMMLV, UNSPSC |
| Compromiso de confidencialidad y tratamiento de datos | Declaración | [firma] rep. legal | Ley 1581/2012 |
| Carta de descuento / oferta vinculante (si el TdR lo pide) | Compromiso económico | [firma] rep. legal | % o valor |
| Política de gobernanza de IA (si aplica) | Documento técnico | — | supervisión humana, trazabilidad |
| Modelo de consentimiento informado (si hay diagnóstico) | Documento técnico | — | finalidad, datos |

## 3. Exemplars reales en el historial (reutilizar como base)

- Acuerdo de conformación de consorcio / unión temporal (plantilla editable): conservar en `references/templates/` un acuerdo genérico parametrizable por las empresas del roster (NITs, % participación, representante). Sin nombres de firmas hardcodeados — los completa `pp-anexos` con los datos del proponente que recomendó `pp-proponente`.
- Carta a directivo de aliado (IES) — plantilla genérica en `references/templates/`.
- Carta aval / intención del aliado — plantilla genérica en `references/templates/`.
- Carta de descuento vinculante — plantilla genérica en `references/templates/`.

> Las rutas de exemplars de convocatorias previas viven en `<ruta de convocatorias del usuario>/<proceso>/05-anexos/`. Reutilizar como base solo el texto del formato, nunca datos de empresa de otro proponente.

## 4. Salidas que produce `pp-anexos`

- `05-anexos/<AX-NN>_<nombre>.{docx,pdf}` — un archivo por anexo, numerado según el pliego.
- Los firmables → también copia en `05-anexos/firmar/` + lista de acción humana en `00-estado/ESTADO.md`.
- `05-anexos/00_INDICE_ANEXOS.md` — índice con estado (generado / pendiente de firma / N/A justificado).
