# KB — Causales de rechazo y checklist red-team

> Lo consumen `pp-red-team` y `pp-elegibilidad` (causales como checklist de primer nivel).
> El rechazo —no perder por puntaje— es la causa #1 de derrota. Confirmar las causales
> EXACTAS contra el pliego y sus Documentos Tipo; las de abajo son las recurrentes.

## 1. Subsanable vs no subsanable (clave estratégica)

Marco: Ley 1150/2007 art. 5 par. 1, Ley 1882/2018, Documentos Tipo.

- **Subsanable:** todo lo que NO asigna puntaje y NO mejora la oferta (requisitos habilitantes y de
  forma). La entidad debe permitir subsanar en el término del requerimiento. No subsanar a tiempo
  → rechazo.
- **NO subsanable:** lo que asigna puntaje, lo que mejora la oferta, y **el precio**. No se puede
  completar ni corregir después del cierre.
- Regla práctica: si la ausencia se puede llenar con un documento que ya existía a la fecha de
  cierre y no cambia la oferta, es subsanable. Si crea o mejora la oferta, no.

## 2. Causales de rechazo recurrentes (verificar contra el pliego)

| # | Causal | Evitarla |
|---|---|---|
| 1 | Superar el presupuesto oficial | Tope duro en `pp-economica`; margen de seguridad |
| 2 | No acreditar experiencia mínima habilitante y no subsanar | `pp-experiencia` / `pp-elegibilidad` cierran esto antes |
| 3 | No cumplir capacidad financiera (liquidez, endeudamiento, capital de trabajo) | Calcular indicadores reales vs umbral; figura del proponente (proponente único / consorcio / unión temporal) |
| 4 | Garantía de seriedad ausente, insuficiente o mal expedida y no subsanada | Monto (10 % típico), vigencia (≥ 90 días), tomador correcto (el proponente que recomendó `pp-proponente`), amparos |
| 5 | Estar incurso en inhabilidad o incompatibilidad | Manifestación firmada; verificar listas y conflictos |
| 6 | Información inexacta que impide comparar las ofertas | Triangulación de datos (`pp-triangulacion`) |
| 7 | Oferta artificialmente baja no justificada | Piso seguro (`puntaje-formulas.md` §4) |
| 8 | Presentación extemporánea (después de la hora de cierre) | Cargar T-2 horas; reloj del portal SECOP II |
| 9 | Documentos sin firma del representante legal / sin facultad | QA de firmas; verificar cuantía de facultades en cámara |
| 10 | Condicionar la oferta o presentarla parcial | Revisar lenguaje condicional |
| 11 | Participar en más de una propuesta (mismo beneficiario real) | Verificar que las empresas del roster / aliados no estén en ofertas rivales |
| 12 | No aportar documento de la figura del proponente / mal estructurado | Acuerdo de consorcio o unión temporal firmado, % de participación, representante |
| 13 | RUP no vigente, en firme, o sin UNSPSC/clasificación exigida | Verificar fecha de renovación y firmeza |
| 14 | EEFF no firmados / sin dictamen de revisor fiscal cuando se exige | Paquete financiero completo y firmado |
| 15 | No suscribir el anexo técnico / formatos oficiales obligatorios | Inventario de formatos del pliego |
| 16 | Incurso en lista restrictiva (SARLAFT/OFAC/ONU) | Consulta y manifestación |
| 17 | No cumplir el equipo mínimo (perfil/título/experiencia) | `pp-equipo` cierra rol por rol |
| 18 | Errores aritméticos no corregibles en la oferta económica | Validación numérica de `pp-economica` |

## 3. Checklist red-team (atacar la propuesta como evaluador hostil)

Antes de enviar, `pp-red-team` recorre, por cada ítem: ¿esto nos saca? ¿con qué cláusula del pliego?

- [ ] Valor de oferta ≤ presupuesto oficial, con todos los impuestos incluidos.
- [ ] Experiencia: cada contrato acreditado cumple objeto, valor (SMMLV), vigencia y UNSPSC exigidos.
- [ ] Capacidad financiera: indicadores reales (no supuestos) ≥ umbral del pliego.
- [ ] Equipo mínimo: cada rol con título exacto, posgrado exacto, años exactos, certificación exacta.
- [ ] Garantía de seriedad: monto, vigencia, tomador (el proponente seleccionado, con NIT correcto), amparos.
- [ ] Figura del proponente coherente con la cláusula del pliego (no "cada integrante" incumplido).
- [ ] Documento de la figura del proponente (consorcio / unión temporal) firmado, con % de participación y representante designado.
- [ ] Todas las firmas del representante legal presentes y con facultad suficiente.
- [ ] Formatos oficiales del pliego diligenciados y suscritos (sin inventar formato propio).
- [ ] Manifestaciones legales completas (inhabilidades, incompatibilidades, SARLAFT, multas/sanciones).
- [ ] RUP vigente, en firme, con clasificación UNSPSC exigida.
- [ ] EEFF firmados + dictamen + notas + certificación contador/revisor.
- [ ] Pago de seguridad social y parafiscales al día (certificación ≤ exigencia del pliego).
- [ ] Cero información inexacta o inconsistente entre documentos.
- [ ] Cero lenguaje que condicione la oferta.
- [ ] Citas normativas vigentes (sin normas derogadas — coordina con `pp-triangulacion`).
- [ ] Cumplimiento de límites formales (páginas, tamaño de archivo, foliación, índice, formato PDF/A).
- [ ] Plazo de ejecución ofrecido ≤ plazo máximo del pliego.

## 4. Salidas que produce `pp-red-team`

- `02-investigacion/17_RED_TEAM.md` — por cada causal/ítem: estado (riesgo alto/medio/bajo),
  cláusula del pliego, evidencia, acción correctiva, owner. Veredicto: ¿enviable o hay causal abierta?
- Toda causal de riesgo alto es P0 y bloquea el cierre hasta resolverse → `00-estado/ESTADO.md`.
