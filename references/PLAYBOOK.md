# Playbook · Propuestas para convocatorias públicas (SECOP II)

> SOP reutilizable para investigar, entender el contexto, revisar la convocatoria y escribir la propuesta. Versión 1.0 — destilada de procesos reales de contratación estatal colombiana (licitación pública, selección abreviada, concurso de méritos, mínima cuantía, contratación directa).
>
> Voz: primera persona plural. Frases cortas. Verbo al inicio. Sin emojis. Bullets. Métricas concretas.

---

## 0. Filosofía

- Vender claridad metodológica, no marketing.
- Investigar como auditor, escribir como editor jefe, decidir como gerente de propuesta.
- Cada afirmación cuantitativa con fuente o método de medición declarado.
- Cada decisión narrativa anclada a un insumo documental verificable.
- Cero invención de datos. Marcar `[VERIFICAR]` antes que mentir.
- Cero copy-paste entre propuestas del mismo cliente. ADN narrativo diferenciado.
- Cerrar bloqueantes habilitantes (P0) antes de redactar.
- Producir con paralelización agresiva; sintetizar con un humano (o un agente editor jefe).

---

## 1. Estructura de carpetas canónica

```
<CLIENTE>-<PROYECTO> (<n>) - <MONTO>/
├── 01-pliego/                  # Pliego oficial, anexo técnico, adendas, ficha resumida
├── 02-investigacion/           # Dossiers temáticos numerados (00..NN)
├── 03-matriz/                  # Matriz de cumplimiento (Excel + script generador)
├── 04-propuesta/               # Documento técnico-metodológico
│   ├── Propuesta_<id>.html     # Fuente editable (esqueleto + secciones ensambladas)
│   ├── Propuesta_<id>.pdf      # Salida final
│   ├── sections/               # Una sección por archivo (s01-portada.html ... s23-anexos.html)
│   ├── assets/diagramas/       # SVGs vectoriales (D01..D16)
│   └── styles.css              # Paleta institucional + componentes
├── 05-anexos/                  # CVs, certificados, RUP, EEFF, garantías, cartas formales
├── scripts/
│   ├── assemble.py             # Inyecta sections/*.html en el HTML maestro
│   ├── build_pdf.py            # Renderiza HTML → PDF con Playwright Chromium
│   └── generar_matriz_cumplimiento.py
└── README.md                   # Mapa maestro + decisiones críticas + alertas P0
```

Reglas:
- Mover el pliego original a `01-pliego/` inmediatamente. Renombrarlo con identidad del proceso.
- Cada documento de investigación tiene prefijo numérico (`00_`, `01_`, etc.) para orden de lectura.
- El `README.md` se actualiza al final de cada ciclo: tesis vigente, decisiones bloqueantes, riesgos.

---

## 2. Cuatro fases del proceso

| Fase | Duración típica | Objetivo |
|---|---|---|
| **F1 · Descubrimiento** | T-30 a T-14 | Entender pliego, contexto, competencia. Elegir proponente y figura jurídica |
| **F2 · Alineación** | T-14 a T-10 | Matriz de auditoría, decisiones P0, contratos y compromisos con aliados |
| **F3 · Producción** | T-10 a T-2 | Redacción del documento, diagramas, anexos, QA multicapa |
| **F4 · Cierre** | T-2 a T-0 | Build PDF final, carga SECOP II, envío |

T-N = días corrientes al cierre del proceso.

---

## 3. Fase 1 · Descubrimiento (investigación ultra-exhaustiva)

### 3.0. Elección del proponente

Antes de evaluar cumplimiento, decidir desde QUÉ empresa (o figura) presentarse. La skill `pp-proponente` recomienda el proponente:
- Evalúa cada empresa del roster (`references/roster/<empresa>.md`) contra los habilitantes del pliego.
- Determina la figura jurídica óptima (proponente único · consorcio · unión temporal).
- Recomienda el proponente que mejor cubre los habilitantes con el menor riesgo.

Todo el resto del pipeline asume "el proponente que recomendó `pp-proponente`". El ground-truth de capacidades es el roster de fichas (una por empresa) más la plantilla `references/ficha-empresa.template.md`; el inventario de equipo es `references/perfiles-equipo.template.md`.

### 3.1. Lectura forense del pliego

Antes de cualquier otra cosa:
- Leer el pliego completo (no la ficha resumida).
- Subrayar literalmente requisitos habilitantes con frases tipo "cada integrante deberá", "será causal de rechazo", "el proponente debe acreditar".
- Identificar la cláusula que define la figura jurídica admisible (proponente único · consorcio · UT · sociedad futura).
- Listar los códigos UNSPSC exigidos (al menos N entre {…}).
- Extraer el equipo mínimo con sus requisitos específicos (pregrado, posgrado, años de experiencia, certificaciones).
- Capturar criterios de evaluación con peso.
- Capturar plazo de ejecución del contrato (no confundir con plazo del proceso).
- Anotar obligaciones específicas — son la lista de chequeo de capítulos.

Producto: `02-investigacion/00_ANALISIS_ESTRATEGICO.md` con secciones:
- Resumen ejecutivo (15 líneas)
- Identidad y datos del proceso
- Comprensión del objeto (qué SÍ es, qué NO es)
- Diferencias críticas vs procesos previos del mismo cliente
- Requisitos habilitantes (jurídicos · financieros · técnicos · organizacionales)
- Estructura esperada del documento técnico
- Criterios de evaluación
- Cronograma del proceso
- Riesgos identificados con mitigación
- Tesis estratégica recomendada

### 3.2. Dimensiones a investigar en paralelo

Lanzar agentes simultáneos sobre estas dimensiones (no secuenciales):

1. **Marco institucional del cliente** — historia, normativa, planes estratégicos, modelos pedagógicos/operativos, acuerdos vigentes.
2. **Beneficiario técnico** — la unidad que recibirá el producto. Su historia, líneas estratégicas, decisor concreto, sus prioridades públicas, qué valora.
3. **Producto/objeto contractual** — antecedentes, versiones previas, problemas públicos, lecciones aprendidas.
4. **Aliado o IES candidata** — acreditaciones, grupos de investigación, capacidad financiera pública, EEFF, RUP, experiencia previa con el cliente, vínculos con el equipo del proponente, riesgos reputacionales.
5. **Inteligencia competitiva** — adjudicaciones históricas en SECOP I/II, perfil de los 3-5 competidores más probables, sus argumentos típicos, sus vulnerabilidades documentables.
6. **Marco metodológico** — frameworks aplicables al objeto, instrumentos, benchmarking internacional, estándares técnicos (ISO, NTC, etc.).
7. **Marco normativo aplicable** — leyes, decretos, sentencias, conceptos de entidades reguladoras (Colombia Compra Eficiente / ANCP-CCE, etc.).
8. **Inteligencia decisor** — perfil del jefe que firma la adjudicación, sus mensajes públicos, su trayectoria, conflictos de interés a evitar.

Cada agente produce un `02-investigacion/0N_*.md` con 300-900 líneas, fuentes citadas, hipótesis marcadas explícitamente.

### 3.3. Dictamen jurídico de la figura del proponente

Sin esto no se redacta nada. Decisión P0 absoluta.
- Validar si el pliego permite consorcio/UT con miembros heterogéneos.
- Si exige "cada integrante" con cualidad X y el proponente seleccionado no la tiene → única vía es proponente único + subcontrato.
- Producto: `02-investigacion/05_DICTAMEN_JURIDICO_PROPONENTE.md` con marco normativo, análisis comparativo de rutas, recomendación, borrador de contrato bilateral (15-20 cláusulas), plan B activable.

### 3.4. Matriz de auditoría

Antes de empezar a escribir, mapear todas las dimensiones contra el estado real:
- 100-150 dimensiones agrupadas en 15-18 bloques.
- Por dimensión: estado `[OK]`/`[~]`/`[X]`, impacto, prioridad P0/P1/P2, owner, plan de cierre.
- Resumen en cuadro de mando con conteo de OK / parcial / faltante / bloqueantes.
- Producto: `02-investigacion/06_MATRIZ_AUDITORIA.md`.

Sirve para:
- Decidir qué cierra el usuario, qué cierran los agentes, qué cierra el aliado.
- Comunicar al equipo el alcance real.
- Cerrar bloqueantes habilitantes antes de redactar.

---

## 4. Fase 2 · Alineación

### 4.1. Carta formal al aliado

Si la propuesta depende de un aliado (IES, socio operativo, contraparte), enviar UNA carta consolidada:
- Dirigida al máximo directivo, con copia a las áreas operativas.
- Lista priorizada de requerimientos por dependencia, con plazo, formato y código.
- Cronograma de los días que quedan hasta el cierre.
- Plan B en caso de no compromiso.
- Producto: `05-anexos/Carta_<emisor>_a_<aliado>_<fecha>.{md,html,pdf}`.

### 4.2. Decisiones bloqueantes a cerrar

- Figura jurídica del proponente.
- Aliado IES y porcentaje de participación.
- Códigos UNSPSC en RUP de cada parte (verificar).
- Grupos de investigación reconocidos por la autoridad competente (MINCIENCIAS o equivalente).
- Capacidad financiera del proponente.
- Identidad nominal del equipo mínimo (con certificaciones).
- Garantías (seriedad, cumplimiento, calidad).

### 4.3. Plan editorial

Diseñar antes de escribir:
- Índice maestro con 18-25 secciones, páginas estimadas por sección.
- Tesis vinculante (una sola frase, máximo 8 palabras).
- 3 ejes narrativos diferenciadores (rigor metodológico · alineación institucional · capacidad técnica única).
- Voz, tono, vocabulario obligatorio y prohibido.
- Paleta visual y tipografía diferenciada de propuestas previas.
- Calendario editorial día por día.
- Plan QA en 5-7 capas.

Producto: `02-investigacion/14_PLAN_EDITORIAL.md` + `04-propuesta/ESTRUCTURA_DOCUMENTO_TECNICO.md`.

---

## 5. Fase 3 · Producción

### 5.1. Infraestructura común antes de redactar

Crear primero:
- `04-propuesta/styles.css` con paleta institucional y componentes (`.lead`, `.callout`, `.callout.evidence`, `.callout.tech`, `.kpi-row`/`.kpi`, `.cols-2`/`.cols-3`, `.tag` con variantes warn/ok/tech, `.signature` con `.name`/`.role`, `.diagram-placeholder`, `.page-dark`).
- `04-propuesta/Propuesta_<id>.html` esqueleto con una `<section class="page" id="sNN-slug">` por página, comentarios `[REDACTAR: …]` describiendo el contenido esperado.
- `scripts/assemble.py` que reemplaza el contenido de cada `<section id="…">` con el archivo correspondiente en `sections/`.
- `scripts/build_pdf.py` con Playwright Chromium, formato Letter, márgenes 0 (los maneja el CSS).

Ventajas:
- Permite paralelizar la redacción sin conflictos de escritura.
- Permite regenerar el PDF en segundos tras cualquier cambio.
- Permite QA targeted por sección.

### 5.2. Orquestación de agentes redactores

Distribución por afinidad temática (no por número de páginas). Plantilla mental:

| Agente | Secciones típicas |
|---|---|
| W1 — Apertura | Portada · Carta · Resumen ejecutivo · Comprensión del objeto |
| W2 — Pedagogía/Producto | Modelo del cliente · Matriz hallazgo→decisión · Arquitectura del producto |
| W3 — Jurídico-institucional | Perfil del proponente · Experiencia y capacidad técnica |
| W4 — Marco metodológico | Framework propio · Plan de análisis y triangulación |
| W5 — Plan operativo | Instrumentos · Plan de campo · Muestreo · Ética |
| W6 — Tecnología/Innovación | Arquitectura técnica · Diferenciadores tech · Transferencia |
| W7 — Equipo/Investigación | Equipo extendido · Grupos de investigación |
| W8 — Calidad/Gobernanza | Calidad institucional · PI · Confidencialidad · Gobernanza |
| W9 — Cierre operativo | Cronograma · Manifestaciones formales · Anexo de soportes |

### 5.3. Anatomía de un prompt para agente redactor

Cada prompt incluye:

1. **Rol** — quién eres (editor sénior · metodólogo PhD · arquitecto técnico).
2. **Misión** — qué secciones redactas y por qué.
3. **Contexto vinculante** — proponente seleccionado, aliados, tesis, cifras canónicas, decisor.
4. **Insumos canónicos** — lista de archivos en `02-investigacion/` que debes leer antes de escribir.
5. **Archivos de salida** — tabla con `archivo · sección · contenido principal`.
6. **Convenciones de escritura** — voz, tono, lenguaje obligatorio, palabras prohibidas, cifras canónicas.
7. **CSS disponible** — clases concretas que puedes usar.
8. **Contenido específico por archivo** — qué debe ir en cada uno (qué `.lead`, qué `.kpi-row`, qué `.callout`, qué tabla, qué listado).
9. **Verificación post-escritura** — comandos para confirmar archivos creados.
10. **Reporte esperado** — qué te devuelve el agente al final.

Reglas de oro:
- Cada prompt es **autocontenido**: el agente no comparte memoria con el padre.
- Insumos siempre con **rutas absolutas**.
- Datos del proponente: tomar del roster (`references/roster/<empresa>.md`) y de `perfiles-equipo.template.md`.
- Datos críticos (cifras, fechas, nombres, resoluciones) listados **explícitamente** en el contexto.
- Frases y palabras prohibidas listadas **literalmente**.
- Especificar **CSS disponible** para que no inventen clases.
- Pedir al agente que **lea el esqueleto HTML antes** de escribir, así sus headers coinciden.

### 5.4. Diagramas

Generar SVGs vectoriales:
- Un agente diseñador después de la redacción.
- Paleta y tipografía consistentes con el CSS.
- Layouts: línea de tiempo · pentágono concéntrico · ciclo con flechas · organigrama · matriz · Gantt · 5 capas apiladas · pirámide invertida · mapa de procesos · mockup.
- Cada SVG entre 4-15 KB, sin imágenes embebidas, sin scripts.
- Carpeta `04-propuesta/assets/diagramas/` con nombre `DNN_slug.svg`.
- El agente inyecta los SVG reemplazando los `.diagram-placeholder` en las secciones correspondientes.

---

## 6. QA multicapa

7 capas antes de cargar en SECOP II:

| Capa | Responsable | Foco |
|---|---|---|
| 1 · Auto-revisión | Redactor primario | Completitud, citas, voz, palabras prohibidas |
| 2 · Par técnico | Especialista del área | Corrección técnica por familia (jurídico, pedagógico, metodológico, tecnológico) |
| 3 · Editor jefe | Editor sénior / agente QA | Coherencia narrativa, redundancias, ortotipografía, cifras canónicas |
| 4 · Cumplimiento | Líder de propuesta | Matriz Excel: cada requisito del pliego cubierto |
| 5 · Legal | Abogado | Manifestaciones, inadmisibilidades, listas restrictivas |
| 6 · Visual | Diseñador | Paleta, tipografía, foliación, tablas, imágenes |
| 7 · Aprobación | Representante legal | Firma, sello, autorización envío |

### 6.1. Capa 3 (editor jefe) — checklist

Frentes:
- **A · Coherencia de datos** — cifras canónicas idénticas en todas las menciones (presupuesto, SMMLV, universos, muestras, plazos, créditos, resoluciones).
- **B · Voz y prohibiciones** — primera persona plural consistente, palabras prohibidas (competidores, escándalos), frases vacías, anglicismos.
- **C · Estructura** — encabezados consistentes, tesis presente N veces, capítulos diferenciadores vs propuestas previas.
- **D · Marcadores `[VERIFICAR]`** — inventario completo agrupado por dueño.
- **E · Recomendaciones P0/P1/P2** — acciones concretas con texto sugerido.

Producto: `02-investigacion/15_QA_EDITORIAL_CAPA3.md` con semáforo global (verde/amarillo/rojo) y conteo de hallazgos por prioridad.

---

## 7. Convenciones de escritura (estilo institucional adaptado a propuesta pública)

### 7.1. Voz y tono

- Primera persona plural ("proponemos", "realizaremos", "nuestro equipo").
- Tono institucional, riguroso, propositivo.
- Cero marketing. Cero exclamaciones. Cero emojis.
- Voz secundaria "se" impersonal académico solo en capítulos metodológicos densos.
- Lenguaje inclusivo (plurales y términos colectivos).

### 7.2. Vocabulario obligatorio vs prohibido

| Familia | Preferido | Prohibido |
|---|---|---|
| Formación / capacitación | Ser/Saber/Hacer · TIC/TAC/TEP · B-learning · discente · modelo pedagógico vigente del cliente | "formación virtual" genérico · "modalidad online" · "e-learning" suelto |
| Metodológico | CIPP · Kirkpatrick · Phillips · CoI · OBE · triangulación · α de Cronbach · CVR Lawshe · W de Kendall · IQR · AFC | "investigación cuali-cuanti" sin método declarado |
| Tecnológico | LMS · xAPI · SCORM · WCAG 2.1 AA · UDL 3.0 · RAG · LLM auditado · supervisión humana · trazabilidad | "IA mágica" · "transformación digital" · "innovación disruptiva" |
| Jurídico | Decreto 1082/2015 · Ley 80/1993 · Ley 1150/2007 · Manual ANCP-CCE / Colombia Compra Eficiente | Adjetivación valorativa de normas o jurisprudencia |
| Competidor / contexto sensible | "lecciones aprendidas" · "oportunidades de mejora" · "hallazgos del diagnóstico" | Nombre propio del competidor · "tutela" · "escándalo" · "rosca" · "captura" · "clientelismo" · nombres de personas politizadas |

### 7.3. Frases vacías prohibidas

- "de talla mundial"
- "de la más alta calidad"
- "soluciones integrales"
- "transformación 360°"
- "agentes de cambio"
- "rompiendo paradigmas"
- "el equipo más comprometido"
- "experiencia única"
- "metodología innovadora" sin nombrarla
- "alta probabilidad de éxito"

### 7.4. Anglicismos a evitar

- "skills" → competencias
- "engagement" → implicación / compromiso
- "feedback" → retroalimentación
- "deadline" → fecha límite
- "stakeholder" → actor de interés / audiencia
- "framework" se admite solo cuando es nombre propio

### 7.5. Cifras, fechas y unidades

- Moneda: "COP 3.344.902.352" (punto miles, sin decimales en sumas grandes).
- SMMLV: "1.910,38 SMMLV" (coma decimal).
- Fechas en cuerpo: "29 de mayo de 2026".
- Fechas en tablas: "29-may-2026" o "29/05/2026".
- Porcentajes: "≥ 80 %" (espacio fino antes del %).
- Estadística: "α ≥ 0,80", "W de Kendall ≥ 0,5", "IQR ≤ 1,5".
- Números: palabras del uno al nueve; dígitos del 10 en adelante (excepto en tablas).

### 7.6. Citación normativa

- "Ley 80/1993 art. 32 num. 2"
- "Decreto 1082/2015 art. 2.2.1.2.1.3.2"
- "Sentencia T-323/2024, Corte Constitucional"
- "Resolución MEN 011487 del 6 de junio de 2025"
- "ISO 21001:2018 — *Educational organizations management systems*" (cursiva en título)
- "NTC 6256:2018"
- Referencias académicas con APA 7

### 7.7. Capitalización

- Nombres propios completos en primera mención, sigla en adelante.
- Cargos en minúscula en cuerpo ("el rector"), mayúscula como tratamiento ("el Rector firma").
- Documentos con mayúscula institucional ("Anexo Técnico", "Modelo Pedagógico").

### 7.8. Ortotipografía

- Negritas: una palabra clave por párrafo como máximo. Nunca subrayar.
- Cursivas: títulos de libros, revistas, sentencias, normas técnicas, palabras extranjeras.
- Comillas latinas «…» o tipográficas "…", consistencia en todo el documento.
- Guion largo "—" para incisos; guion medio "-" solo en compuestos.

---

## 8. Anti-patrones a evitar

- Empezar a redactar antes de elegir el proponente y cerrar la figura jurídica.
- Reutilizar el ADN narrativo de una propuesta previa al mismo cliente (el comité evaluador lo nota).
- Inventar datos (NIT, cédulas, fechas, contratos) en lugar de marcar `[VERIFICAR]`.
- Mencionar al competidor por nombre, aunque sea negativamente.
- Politizar (referencias a tutelas, escándalos, denuncias mediáticas, conflictos de interés).
- Dejar tesis ausente en el resumen ejecutivo y la carta de presentación.
- Acumular promesas sin sustento metodológico declarado.
- Confundir plazo del programa que se diseña con plazo del contrato.
- Dejar `[VERIFICAR]` sin tag visual (tienen que estar visibles en el QA).
- Mezclar paleta y tipografía con propuestas previas del mismo cliente.
- Olvidar capítulo dedicado al sistema de calidad del cliente (MIPG, SIGCMA, etc.).
- Olvidar capítulo de transferencia de capacidad instalada.
- Producir PDF sin pasar las 7 capas de QA.

---

## 9. Cronograma tipo (T-N días)

Asumiendo cierre del proceso en T=0 y descubrimiento del proceso en T=-30 (caso ideal). Si el descubrimiento llega tarde (T=-14), comprimir F1.

| Día | Actividad |
|---|---|
| **T-30 a T-21** | Lectura forense del pliego · Elección de proponente · Carga 8 agentes paralelos de investigación · Dictamen jurídico |
| **T-21 a T-17** | Matriz de auditoría · Carta formal al aliado · Definir IES / figura jurídica |
| **T-17 a T-14** | Plan editorial · Esqueleto HTML + CSS · Inicio gestión documental (RUP, EEFF, resoluciones, certificaciones MINCIENCIAS) |
| **T-14 a T-10** | Producción del documento técnico — 9 agentes redactores en paralelo |
| **T-10 a T-7** | Diagramas SVG · Inyección en HTML · Build PDF v1 · QA Capa 3 |
| **T-7 a T-4** | Reemplazo de `[VERIFICAR]` con datos reales · Aplicar correcciones P0 del QA · PDF v2 |
| **T-4 a T-2** | QA Capas 4-6 · Matriz Excel actualizada · Garantía de seriedad emitida · Firmas |
| **T-2 a T-1** | QA Capa 7 (representante legal) · Carga preliminar en SECOP II |
| **T-0** | Envío final SECOP II (mínimo 4 horas antes del cierre) |

---

## 10. Matriz de auditoría (plantilla mínima)

Bloques estándar:

| Bloque | Dimensiones típicas |
|---|---|
| A · Pliego y normativa | Pliego oficial · Anexo Técnico · Adendas · Minuta · Formatos oficiales · Criterios de evaluación |
| B · Marco institucional cliente | Modelo del cliente · Plan estratégico vigente · Acuerdos normativos · Sistema de calidad · Decisor |
| C · Aliado IES | Resoluciones MEN · Facultad · Grupos investigación · EEFF · RUP · Experiencia previa |
| D · Proponente / aliado tecnológico | RUP · Stack técnico · CVs · Productos académicos · Gobernanza |
| E · Equipo mínimo | Por cada rol: candidato, pregrado, posgrado, experiencia, certificaciones |
| F · Experiencia habilitante | Contratos por UNSPSC con certificaciones |
| G · Indicadores financieros | Liquidez · Endeudamiento · Capital de trabajo · EEFF · Revisor fiscal |
| H · Metodología | Framework, instrumentos, validación, análisis |
| I · Diseño del producto | Comparativo, malla, syllabus, mockup, arquitectura |
| J · Sistema de calidad | Mapa procesos · Procedimientos · Plantillas · Indicadores |
| K · Inteligencia competitiva | Adjudicaciones históricas · Perfil competidores · Decisor · Argumentario |
| L · Documento técnico | Índice · Tesis · Voz · Diseño visual · QA |
| M · Anexos y soportes | 25-30 anexos AX-NN |
| N · Cronograma interno | Calendario día a día · Dependencias |
| O · Riesgos | Matriz 5×5 con mitigación |
| P · Criterios de evaluación | Factor · puntaje · evidencia |

Para cada dimensión: estado · brecha · impacto · prioridad · owner · plan de cierre.

---

## 11. Checklist final pre-envío

- [ ] Pliego oficial y todas las adendas descargadas y archivadas
- [ ] Proponente y figura jurídica decididos con dictamen
- [ ] Acuerdo bilateral con aliado tecnológico firmado
- [ ] 4 resoluciones MEN del IES (personería · funcionamiento · acreditación institucional · acreditación de programa)
- [ ] RUP vigente del proponente con UNSPSC verificados
- [ ] EEFF firmados por revisor fiscal con dictamen
- [ ] Certificación SSI y parafiscales últimos 6 meses
- [ ] Tarjeta profesional y certificación JCC del revisor fiscal
- [ ] Acta del órgano directivo autorizando la presentación
- [ ] CVs del equipo mínimo (9-15 perfiles) con diplomas y certificaciones
- [ ] Certificaciones MINCIENCIAS de los perfiles que las requieren
- [ ] Certificación de fabricante LMS (si aplica)
- [ ] Certificaciones de experiencia de 4 contratos con UNSPSC
- [ ] Garantía de seriedad emitida (10% del presupuesto, vigencia ≥ 90 días)
- [ ] Carta de presentación firmada por representante legal
- [ ] Manifestaciones legales firmadas (inhabilidades, SARLAFT, listas restrictivas)
- [ ] Anexo Técnico oficial suscrito por representante legal
- [ ] Compromiso de confidencialidad y manejo de datos
- [ ] Matriz Excel de cumplimiento actualizada
- [ ] Documento técnico-metodológico final (PDF/A-1b)
- [ ] Mockups y diagramas finales
- [ ] Política de gobernanza de IA (si aplica)
- [ ] Modelo de consentimiento informado (si hay diagnóstico)
- [ ] 7 capas de QA completas
- [ ] Sumas SHA-256 de archivos finales registradas
- [ ] Carga preliminar SECOP II completada T-1
- [ ] Envío final SECOP II completado mínimo 4 h antes del cierre

---

## 12. Outputs típicos por propuesta

Lo que normalmente queda al final de F3:

| Categoría | Tamaño esperado |
|---|---|
| Documentos de investigación (`02-investigacion/`) | 12-16 archivos · 5.000-8.000 líneas |
| Documento técnico-metodológico (PDF) | 40-60 páginas · 30-50 mil palabras |
| Matriz Excel de cumplimiento | 10-12 hojas · 120-150 requisitos |
| Secciones HTML (`04-propuesta/sections/`) | 50-60 archivos |
| Diagramas SVG | 13-16 archivos · 60-120 KB total |
| Anexos AX (`05-anexos/`) | 25-30 archivos |
| Carta(s) formal(es) a aliado(s) | 2-4 archivos (PDF + HTML + MD) |
| Informe QA Capa 3 | 600-800 líneas |
| Scripts utilitarios | 3-5 archivos Python |

---

## 13. Reglas de oro

- Empezar por el pliego oficial, no por la ficha resumida.
- Elegir el proponente y cerrar la figura jurídica antes de cualquier redacción.
- Investigar al decisor tan a fondo como al cliente institucional.
- Reusar paleta y tipografía nunca; diferenciar visualmente cada propuesta.
- Cada cifra del documento tiene una fuente trazable.
- Cada `[VERIFICAR]` tiene un dueño y una fecha de cierre.
- Cada sección abre con una `.lead` que enuncia la tesis local.
- Cada sección cierra con un `.callout.evidence` que resume el aporte.
- Cada agente redactor trabaja sobre un archivo independiente; cero conflictos.
- Cada decisión narrativa diferenciadora consta en un capítulo con título propio.
- El QA Capa 3 es no negociable.
- Enviar T-2 horas antes del cierre, no en el minuto final.

---

*Versión 1.0 · Documento vivo. Actualizar con cada cierre de proceso.*
