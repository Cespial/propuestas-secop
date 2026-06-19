---
name: secop-ii-mecanica
description: "Referencia de la mecánica de contratación estatal colombiana y de la plataforma SECOP II que el pipeline da por sabida: marco normativo (Ley 80/1993, Ley 1150/2007, Decreto 1082/2015, Ley 2195/2022), Colombia Compra Eficiente y SECOP II, modalidades de selección y cuándo aplica cada una, RUP y su rol probatorio, garantía de seriedad de la oferta, subsanabilidad según el parágrafo del art. 5 de la Ley 1150, y SMMLV/TRM como unidad de los umbrales. Es referencia de consulta para las skills, no un instructivo del portal."
---

# KB — Mecánica SECOP II (contratación estatal colombiana)

> Referencia de consulta transversal. La consumen las skills que tocan procesos
> regidos por el régimen colombiano de contratación: `pp-elegibilidad`,
> `pp-experiencia`, `pp-economica`, `pp-puntaje`, `pp-anexos`, `pp-observaciones`,
> `pp-subsanacion`, `pp-red-team`. Esto es la mecánica del **régimen SECOP II**
> (contratación estatal colombiana). Para el contrato de carpetas y salidas, ver `references/SPEC.md`; para la
> doctrina del pipeline, `references/PLAYBOOK.md`.

Esta referencia describe la mecánica, no el clic-a-clic del portal. Confirmamos
siempre los requisitos EXACTOS contra el pliego y sus Documentos Tipo: lo de aquí es
el marco que el pliego concreta.

## 1. Marco normativo (el andamiaje)

El régimen general de contratación estatal se apoya en tres normas troncales más las
reglas de transparencia:

- **Ley 80 de 1993** — Estatuto General de Contratación de la Administración Pública.
  Define principios (transparencia, economía, responsabilidad, selección objetiva),
  tipos de contrato estatal, y las **formas asociativas** del proponente (art. 7:
  consorcio y unión temporal). Es el piso doctrinal.
- **Ley 1150 de 2007** — moderniza la Ley 80. Introduce las **modalidades de
  selección** (art. 2), el deber de **selección objetiva** (art. 5), el **RUP** como
  prueba de requisitos habilitantes (art. 6), y la regla de **subsanabilidad** del
  parágrafo 1 del art. 5 (ver §6). Es la norma que más tocamos en elegibilidad.
- **Decreto 1082 de 2015** — Decreto Único Reglamentario del sector Planeación
  Nacional. Su **Libro 2, Parte 2, Título 1** reglamenta el sistema de compras y
  contratación pública: procedimientos de cada modalidad, requisitos habilitantes,
  criterios de evaluación, **garantías** (incluida la de seriedad de la oferta),
  **gestión de riesgos contractuales** (tipificación, estimación y asignación —
  insumo de la matriz de riesgos de `pp-matriz`), y reglas del RUP. Cuando una skill
  cita "el reglamento", suele ser este decreto.
- **Ley 2195 de 2022** — transparencia y lucha contra la corrupción. Refuerza
  obligaciones de publicidad en SECOP, beneficiario final, régimen de inhabilidades
  e incompatibilidades, y debida diligencia. Toca las manifestaciones legales que
  produce `pp-anexos` (inhabilidades, SARLAFT, beneficiario real) y el lente de
  `pp-red-team`.

Reglas conexas que aparecen seguido: **Ley 1882 de 2018** (precisa la subsanabilidad
y los Documentos Tipo), **Ley 2160 de 2021** y normas posteriores de Documentos Tipo.
Toda cita normativa debe verificarse vigente antes de usarla (lo hace
`pp-triangulacion`); dato no confirmado → `[VERIFICAR]` con dueño y fecha.

## 2. Colombia Compra Eficiente y la plataforma SECOP II

- **Colombia Compra Eficiente (CCE)** — Agencia Nacional de Contratación Pública.
  Rectora del sistema de compras públicas. Expide los **Documentos Tipo** (pliegos
  tipo de obligatorio uso en ciertas obras y servicios), administra **SECOP** y la
  **Tienda Virtual del Estado Colombiano (TVEC)**, y emite circulares y conceptos
  doctrinales que las skills citan como guía interpretativa.
- **SECOP II** — plataforma **transaccional** (no solo de publicidad como el viejo
  SECOP I): el proceso se adelanta íntegramente en línea, la oferta se presenta
  electrónicamente y el portal deja trazabilidad de tiempos. Mecánica relevante para
  el pipeline:
  - **Registro**: proponente y entidad operan con usuario habilitado; la oferta se
    firma y envía desde la cuenta del proponente seleccionado (`pp-proponente`).
  - **Oferta electrónica y sobres**: cuando aplica, la oferta se carga en **sobres
    separados** — típicamente un **sobre técnico/habilitante** y un **sobre económico**
    que solo se abre en la audiencia/etapa correspondiente. El precio nunca se
    expone antes de tiempo.
  - **Cronograma**: fechas absolutas del proceso (publicación, observaciones al
    proyecto de pliego, cierre/presentación, evaluación, traslado, adjudicación). El
    **reloj del portal** marca el cierre — la presentación extemporánea es causal de
    rechazo (cargar con margen, T-2 horas, ver `causales-rechazo.md`).
  - **Observaciones y adendas**: en el periodo de observaciones se moldea el pliego
    (`pp-observaciones`); la entidad responde y formaliza cambios mediante **adendas**.
    Toda adenda altera el pliego y debe leerse — un veredicto sobre pliego sin sus
    adendas es de confianza baja.
  - **Audiencias**: de aclaración / asignación de riesgos, de cierre, de apertura de
    sobre económico y/o de subasta según la modalidad.

No confundir el **plazo del proceso** (cronograma SECOP II) con el **plazo de
ejecución del contrato** (anti-patrón del PLAYBOOK §8).

## 3. Modalidades de selección y cuándo aplica cada una

La modalidad la fija el pliego según objeto y cuantía (Ley 1150 art. 2, reglamentada
por el Decreto 1082/2015). Identificarla es el primer corte porque define el
procedimiento, los habilitantes y **cómo puntúa** (la modela `pp-puntaje`):

- **Licitación pública** — regla general para contratos de mayor cuantía y obra
  pública relevante. Procedimiento más reglado: audiencia de asignación de riesgos,
  observaciones, evaluación por factores ponderados. El precio suele puntuar.
- **Selección abreviada** — para objetos de menor complejidad o cuantía, en sus
  variantes:
  - **Menor cuantía** — bienes/servicios bajo el umbral de menor cuantía de la
    entidad (umbral en SMMLV según el presupuesto anual de la entidad).
  - **Subasta inversa** — bienes y servicios de características técnicas uniformes;
    se compite **bajando el precio** en puja electrónica (lance). El factor decisivo
    es económico.
  - **Acuerdo marco de precios / TVEC** — adquisición a través de la Tienda Virtual
    del Estado Colombiano sobre acuerdos marco vigentes; se compra por catálogo o
    mini-competencia, sin proceso de selección completo.
- **Concurso de méritos** — para servicios de **consultoría** y proyectos de
  arquitectura/intelectuales. El **precio NO es factor de evaluación**: gana el mérito
  técnico (experiencia, equipo, metodología). Variantes:
  - **Abierto** — todos los interesados presentan propuesta técnica.
  - **Con precalificación** — primero se conforma una lista corta (precalificados) y
    solo esos presentan oferta. La oferta económica se abre y negocia con el primero
    en el orden de elegibilidad. Es la modalidad típica de muchos de nuestros encargos
    de consultoría.
- **Mínima cuantía** — para contratos cuyo valor no supera el 10% de la menor cuantía
  de la entidad. Procedimiento simplificado, una sola oferta habilitante; suele
  decidir el menor precio entre quienes cumplen.
- **Contratación directa** — sin convocatoria pública, en las causales taxativas de
  la ley (urgencia manifiesta, contratos interadministrativos, ausencia de pluralidad
  de oferentes, prestación de servicios profesionales, etc.). No es competencia
  abierta; rara vez es nuestro terreno.

Implicación práctica para el pipeline: en **concurso de méritos** no ofertamos para
"ganar por precio" sino por puntaje técnico (`pp-valor-agregado` + `pp-equipo` +
`pp-experiencia`); en **licitación / subasta / mínima cuantía** el precio puntúa o
decide y `pp-economica` modela el valor que maximiza el puntaje sin sacrificar la
utilidad mínima.

## 4. RUP y su rol probatorio

El **Registro Único de Proponentes (RUP)** —administrado por las cámaras de comercio—
es el instrumento que **prueba** los requisitos habilitantes (Ley 1150/2007 art. 6;
Decreto 1082/2015). En SECOP II, la entidad verifica el RUP del proponente; lo que el
RUP certifica no se vuelve a pedir como documento suelto. Acredita:

- **Capacidad jurídica** — existencia, representación, facultades.
- **Capacidad financiera** — indicadores con corte a los EEFF inscritos: liquidez,
  endeudamiento, razón de cobertura de intereses. El pliego fija umbrales mínimos
  (ver `economia-aiu-impuestos.md` y la comparación financiera de `pp-elegibilidad`).
- **Capacidad organizacional** — rentabilidad del patrimonio y del activo.
- **Experiencia** — contratos inscritos con su **clasificación UNSPSC** y valor en
  **SMMLV**. Es la base de `pp-experiencia`: el set óptimo de contratos se arma sobre
  lo que el RUP certifica, convertido al SMMLV del año de cada contrato.
- **Capacidad residual (K residual / Kr)** — para obra pública: capacidad de
  contratación remanente del proponente descontados los compromisos en curso. El
  pliego puede exigir un K residual mínimo; si la entidad lo exige y el proponente no
  lo alcanza, es bloqueante.

Reglas que el pipeline vigila (alimentan `causales-rechazo.md`): el RUP debe estar
**vigente y en firme** y contener la **clasificación UNSPSC** exigida. En proponente
plural (consorcio / unión temporal), el pliego define qué aporta cada integrante y si
la experiencia y los indicadores se **suman** o se exigen a "cada integrante" — esa
cláusula la valida `pp-elegibilidad` antes de confirmar la figura.

## 5. Garantía de seriedad de la oferta

Garantiza que el proponente mantendrá su oferta y suscribirá el contrato si resulta
adjudicatario (Decreto 1082/2015). Mecánica y suficiencia que confirmamos contra el
pliego:

- **Mecanismos admisibles** — póliza de seguro de cumplimiento expedida por
  aseguradora vigilada, **garantía bancaria a primer requerimiento**, o **patrimonio
  autónomo / depósito de dinero** según lo que admita el pliego.
- **Monto (suficiencia)** — típicamente **10% del presupuesto oficial** (o del valor
  de la oferta), salvo regla especial del pliego.
- **Vigencia** — desde la presentación de la oferta y por el término que fije el
  pliego (con frecuencia **≥ 90 días** o hasta la firma del contrato y aprobación de
  la garantía de cumplimiento).
- **Tomador / asegurado** — el **proponente** (con NIT correcto; en proponente plural,
  a nombre de **todos** los integrantes con su % de participación), a favor de la
  **entidad** como asegurada/beneficiaria.
- **Amparos** — los que exija el pliego (no suscripción del contrato, retiro de la
  oferta, no ampliación de vigencia, etc.).

Garantía ausente, insuficiente, mal expedida (tomador errado, vigencia corta, monto
bajo) **y no subsanada** es causal de rechazo recurrente (`causales-rechazo.md` §2.4).
La produce y verifica `pp-anexos`; `pp-red-team` la audita.

## 6. Subsanabilidad — parágrafo 1 del art. 5 de la Ley 1150

Regla central de toda la estrategia de cierre y subsanación. Marco: **Ley 1150/2007
art. 5 parágrafo 1**, precisado por la **Ley 1882/2018** y los Documentos Tipo.

- **Es subsanable** todo lo que **NO asigna puntaje y NO mejora la oferta** —
  requisitos habilitantes y de forma. La entidad **debe permitir** subsanarlo dentro
  del término del requerimiento, hasta antes de la adjudicación. No subsanar a tiempo
  → rechazo (la oportunidad existe, perderla es nuestro error).
- **NO es subsanable** lo que **asigna puntaje**, lo que **mejora la oferta**, y **el
  precio**. No se completa ni corrige después del cierre.
- **Regla práctica**: si la ausencia se llena con un documento que **ya existía a la
  fecha de cierre** y no cambia la oferta, es subsanable. Si crea o mejora la oferta,
  no. El **precio nunca se subsana** — por eso `pp-economica` debe quedar bien a la
  primera y `pp-subsanacion` jamás "ajusta" el valor ofertado.

Esta regla gobierna `pp-subsanacion` (qué se puede responder post-envío), el lente de
causales de `pp-elegibilidad` (subsanable vs no subsanable como clasificación de cada
causal), y el checklist de `pp-red-team`. Detalle operativo en
`subsanacion-observaciones.md` y `causales-rechazo.md` §1.

## 7. SMMLV y TRM como unidad de los umbrales

Los umbrales del régimen (cuantías de modalidad, valores de experiencia, monto de
garantías) se expresan en **SMMLV** (Salario Mínimo Mensual Legal Vigente) y, en
contratos o referencias en moneda extranjera, se convierten con la **TRM** (Tasa
Representativa del Mercado).

- El **SMMLV se fija por decreto cada año**; su valor es **volátil**. Esta referencia
  **no** lo congela: el valor vigente es **[VERIFICAR EN RUNTIME]** — confirmar el
  SMMLV del año en curso (y el del año de cada contrato histórico, para `pp-experiencia`)
  antes de cualquier cálculo. Igual la **TRM**, que es diaria: usar la del corte que
  fije el pliego, **[VERIFICAR EN RUNTIME]**.
- Conversión de experiencia: cada contrato se valora con el **SMMLV del año del
  contrato**, no el actual (`experiencia-habilitante.md` §3). Mezclar años infla o
  desinfla el valor acreditado.
- Conversión de umbrales: cuantía de modalidad y monto de garantía se calculan con el
  **SMMLV vigente** al momento del proceso.

Las skills que dependen de estos valores (`pp-economica`, `pp-experiencia`,
`pp-puntaje`, `pp-elegibilidad`) los tratan como **cifra canónica**: se declara una
sola vez en `00-estado/ESTADO.md` (con su fuente y fecha de verificación) y se reúsa
idéntica en todo el documento. Detalle de costeo, impuestos y estampillas en
`economia-aiu-impuestos.md`.

## 8. Reglas de uso de esta referencia

- Es mecánica de **consulta**, no instructivo del portal ni sustituto del pliego.
  Confirmar siempre los requisitos EXACTOS contra el pliego y sus Documentos Tipo.
- Mecánica del **régimen SECOP II** (contratación estatal colombiana, Ley 80/1150 + Dto 1082/2015).
- Toda cita normativa se usa solo si está **vigente** (verifica `pp-triangulacion`);
  dato no confirmado → `[VERIFICAR]` con dueño y fecha.
- SMMLV y TRM son **[VERIFICAR EN RUNTIME]**: nunca asumir un valor.
- Estilo (PLAYBOOK §7): primera persona plural, frases cortas, sin emojis, sin
  marketing.
