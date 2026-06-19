---
name: pp-pulido
description: "QA de editor jefe (capa 3) sobre la propuesta ensamblada: verifica coherencia de cifras canónicas idénticas en todas las menciones, voz en primera persona plural, ausencia de palabras prohibidas y frases vacías, estructura y presencia de la tesis, inventario de marcadores [VERIFICAR] agrupados por dueño, y un lente editorial de causal de rechazo que marca señales tempranas de lenguaje que condicione la oferta o contradiga habilitantes. Emite un informe con semáforo y recomendaciones P0/P1/P2 con texto sugerido, y aplica las correcciones P0. Úsala tras producir el documento, antes de la triangulación y el cierre."
---

# pp-pulido — QA editor jefe (capa 3)

Paso 8 del pipeline (F3 · Producción). Operacionaliza el PLAYBOOK §6.1.
Lee siempre primero `references/SPEC.md` (contrato de carpetas y salidas).

Misión: revisar la propuesta ya ensamblada como editor jefe. No reescribe la narrativa;
audita coherencia, voz, estructura, trazabilidad y señales editoriales de causal de rechazo.
Aplica las correcciones P0 directamente.

## Entradas (LEE)

- `00-estado/ESTADO.md` — fase actual, **cifras canónicas** (fuente de verdad), tesis vigente, P0 abiertos, proponente seleccionado (el que recomendó `pp-proponente`).
- `04-propuesta/Propuesta_<id>.html` — documento maestro ensamblado.
- `04-propuesta/sections/sNN-slug.html` — todas las secciones (inner HTML).
- `references/estilo.md` — vara de medición: voz, vocabulario obligatorio/prohibido, cifras, ortotipografía.
- `references/causales-rechazo.md` — causales recurrentes y checklist red-team; base del frente F (lente editorial).
- `references/PLAYBOOK.md §6.1, §7, §8` — checklist capa 3, convenciones, anti-patrones.
- Propuestas previas al mismo cliente (si existen en `<ruta de convocatorias del usuario>`) — para verificar diferenciación de ADN narrativo (PLAYBOOK §8).

## Salidas (ESCRIBE)

- `02-investigacion/15_QA_EDITORIAL_CAPA3.md` — informe con semáforo global y conteo por prioridad.
- `04-propuesta/sections/sNN-slug.html` — correcciones P0 aplicadas in situ.
- `00-estado/ESTADO.md` — actualizado al terminar (fase, semáforo, P0 cerrados/abiertos, próximo paso).

## Subagente y workflow

- Invoca el subagente **`editor-jefe`** (`agents/`) sobre la propuesta ensamblada.
- Opcionalmente apóyate en el workflow `qa-multicapa.js` acotado a la capa 3.
- Prompt autocontenido (PLAYBOOK §5.3): rutas absolutas, cifras canónicas explícitas,
  palabras y frases prohibidas listadas literalmente desde `references/estilo.md`.

## Procedimiento

Antes de empezar: lee `ESTADO.md` y extrae las cifras canónicas declaradas (presupuesto,
SMMLV, universos, muestras, plazos, resoluciones). Son la referencia contra la que se audita.

Recorre los seis frentes del checklist (PLAYBOOK §6.1 + lente de causal de rechazo):

### A · Coherencia de datos

- Verifica que cada cifra canónica aparezca **idéntica** en todas sus menciones.
- Audita: presupuesto, SMMLV, universos, muestras, plazos, créditos, resoluciones, NIT del proponente, fechas.
- Confronta formato contra `estilo.md §7.5` (COP con punto miles, SMMLV con coma decimal, fechas).
- Cualquier divergencia numérica → hallazgo **P0** (un evaluador la detecta y descalifica).

```bash
# Extraer toda mención numérica para cotejar contra las canónicas de ESTADO.md
grep -rEoh '(COP[^<]*|[0-9][0-9.]*[,.]?[0-9]* SMMLV|[0-9]{1,3}(\.[0-9]{3})+)' \
  "<WORKSPACE>/04-propuesta/sections/" | sort | uniq -c | sort -rn
```

### B · Voz y prohibiciones

- Primera persona plural consistente ("proponemos", "realizaremos"). Marca cualquier deriva a primera persona singular o impersonal fuera de capítulos metodológicos.
- Palabras prohibidas: nombre de competidores, términos politizados/sensibles (`estilo.md §7.2`).
- Frases vacías de marketing (`estilo.md §7.3`): "de talla mundial", "soluciones integrales", etc.
- Anglicismos evitables (`estilo.md §7.4`): "skills", "engagement", "feedback", "deadline", "stakeholder".

```bash
# Barrido de frases vacías y anglicismos (ajustar lista a estilo.md)
grep -rniE 'talla mundial|soluciones integrales|transformación 360|rompiendo paradigmas|skills|engagement|feedback|deadline|stakeholder|innovaci[oó]n disruptiva' \
  "<WORKSPACE>/04-propuesta/sections/"
```

### C · Estructura

- Encabezados consistentes (jerarquía y estilo idénticos entre secciones).
- **Tesis presente** las veces requeridas: mínimo en resumen ejecutivo y carta de presentación (anti-patrón PLAYBOOK §8: tesis ausente).
- Cada sección abre con `.lead` (tesis local) y cierra con `.callout.evidence` (PLAYBOOK §13).
- Diferenciación vs propuestas previas al mismo cliente: ADN narrativo, paleta y tipografía distintos.

### D · Inventario de [VERIFICAR]

- Lista completa de marcadores `[VERIFICAR]`, agrupados por **dueño** y con fecha de cierre.
- Cada uno debe ser visible (anti-patrón §8: `[VERIFICAR]` sin tag). Si alguno no tiene dueño → P0.

```bash
grep -rni '\[VERIFICAR\]' "<WORKSPACE>/04-propuesta/sections/" \
  | sed -E 's#.*/(s[0-9]+-[^:]+):.*#\1#' | sort | uniq -c
```

### E · Recomendaciones P0/P1/P2

- **P0**: bloqueante (cifra divergente, tesis ausente, palabra prohibida, `[VERIFICAR]` sin dueño, señal de causal de rechazo del frente F). Con **texto sugerido** listo para pegar.
- **P1**: degrada calidad (frase vacía, anglicismo, encabezado inconsistente).
- **P2**: pulido fino (ortotipografía, comillas, guiones).

### F · Lente de causal de rechazo (editorial)

Lee `references/causales-rechazo.md`. Este frente NO es el ataque adversarial completo
(eso lo hace `pp-red-team`, paso 9b). Aquí solo se cazan **señales tempranas redactadas en el texto**
que, por la forma de escribir, podrían abrir una causal. Tres familias:

- **Lenguaje que condiciona la oferta** (causal recurrente §2.10 / checklist "cero lenguaje que
  condicione la oferta"). Marca verbos y giros condicionales que sujeten la propuesta a un supuesto:
  "siempre que", "sujeto a", "previa aprobación de", "salvo que", "en caso de que la entidad",
  "ofrecemos … condicionado a", "presentamos parcialmente". Estos giros pueden leerse como oferta
  condicional o parcial → señal **P0**.
- **Afirmaciones que contradicen habilitantes**: frases que digan algo distinto a lo declarado en
  `ESTADO.md` (cifras canónicas) o a los habilitantes cerrados en matriz/equipo/económica: plazos
  de ejecución mayores al máximo del pliego, valores que rocen el tope, experiencia o títulos que no
  coincidan con lo acreditado, fechas de RUP/garantía inconsistentes. Toda contradicción declarativa
  → señal **P0** (riesgo de "información inexacta que impide comparar", causal §2.6).
- **Formatos no oficiales / lenguaje que sustituye un formato del pliego**: texto que reemplaza o
  reescribe un anexo o formato obligatorio en lugar de suscribirlo ("anexamos nuestro propio formato",
  "en sustitución del Anexo …", manifestaciones legales redactadas a mano que debían ir en formato
  oficial). Señal **P1/P0** según criticidad del formato (causales §2.15, §2.9).

```bash
# Señales editoriales de oferta condicionada / parcial (ajustar a causales-rechazo.md)
grep -rniE 'siempre que|sujeto a|previa aprobaci[oó]n|salvo que|en caso de que la entidad|condicionad|de forma parcial|presentamos parcial|nuestro propio formato|en sustituci[oó]n del' \
  "<WORKSPACE>/04-propuesta/sections/"
```

- Cada señal va al informe con la causal de `causales-rechazo.md` que dispara y texto sugerido neutro.
- Si una señal es clara causal (lenguaje condicional, contradicción de cifra canónica) → **P0** y se
  corrige in situ. Si es ambigua (¿es realmente condicional o solo un matiz?) → la dejas como
  señal **P1** marcada explícitamente para que `pp-red-team` la ataque a fondo en el paso 9b.

## Informe — `02-investigacion/15_QA_EDITORIAL_CAPA3.md`

Estructura:

- **Semáforo global**: verde / amarillo / rojo.
  - Rojo: hay P0 abiertos en coherencia de cifras, voz, o señal de causal de rechazo (frente F).
  - Amarillo: solo P1/P2 pendientes.
  - Verde: cifras, voz y señales de rechazo limpias; sin P0.
- **Conteo por prioridad**: tabla con P0 / P1 / P2 y total.
- **Frente A..F**: hallazgos con sección, evidencia (cita literal) y texto sugerido.
- **Inventario [VERIFICAR]**: tabla `marcador · sección · dueño · fecha de cierre`.
- **Señales para red-team**: lista de señales del frente F marcadas P1 ambiguas, para que `pp-red-team`
  (paso 9b) las ataque con el pliego en mano.

## Aplicación de correcciones

- Aplica las **P0** directamente en `04-propuesta/sections/sNN-slug.html` con el texto sugerido.
- Reensambla y deja constancia de qué cambió:

```bash
python3 "<WORKSPACE>/scripts/assemble.py"   # reinyecta sections/ en el HTML maestro
```

- Reporta las **P1/P2 al usuario** (no las aplica sin confirmación, para no alterar matices de autor).

## Handoff con pp-red-team (paso 9b)

- **pp-pulido es editorial.** El frente F solo marca señales tempranas de causal de rechazo desde
  la redacción: lenguaje condicional, contradicciones declarativas, sustitución de formatos oficiales.
- **El ataque adversarial completo de rechazo lo hace `pp-red-team`** (paso 9b), que recorre todas las
  causales de `causales-rechazo.md` §3 contra el pliego y sus Documentos Tipo, con veredicto
  enviable / causal abierta. pp-pulido no emite ese veredicto ni cierra causales habilitantes.
- Toda señal del frente F que no sea un P0 editorial inequívoco se traspasa a `pp-red-team` vía la
  sección "Señales para red-team" del informe. No la des por resuelta aquí.

## Reglas

- Usa `references/estilo.md` como única vara de estilo y `references/causales-rechazo.md` como
  base del frente F. No improvises criterios.
- **Cero invención**: si una cifra no cuadra y no hay fuente canónica, márcala `[VERIFICAR]`, no la "corrijas" inventando.
- **Re-ejecutable**: corre el ciclo hasta semáforo **verde en cifras, voz y señales de rechazo**. Las P1/P2 pueden quedar abiertas con aviso.
- Al terminar, actualiza `ESTADO.md`: fase = "F3 · pulido capa 3 completo", semáforo, P0 cerrados/abiertos, señales traspasadas a red-team, próximo paso = `pp-triangulacion`.
- No empaca dossiers internos (SPEC §6): el informe QA es interno, no entregable cliente-facing.
