---
name: pp-puntaje
description: "Modela el puntaje y la probabilidad de victoria de una convocatoria: identifica la modalidad (concurso de méritos sin precio vs licitación con precio), reconstruye los factores de evaluación y sus pesos del pliego, proyecta nuestro puntaje por factor, calcula el valor esperado del puntaje económico sobre los métodos de precio que se sortean (media aritmética/geométrica/menor valor), estima la probabilidad de quedar primero en orden de elegibilidad (pWin) frente a competidores probables, y rankea el punto marginal de puntaje más barato de conseguir. Úsala para decidir dónde invertir el esfuerzo y qué precio ofertar."
---

# pp-puntaje — Modelo de puntaje y pWin

Paso 4b del pipeline (F2). Skill analítica: no redacta propuesta ni invoca subagentes.
Convierte los criterios del pliego en un modelo cuantitativo de puntaje, probabilidad de
victoria y priorización de esfuerzo. Lee siempre `references/SPEC.md` (contrato de carpetas).

`$PLUGIN` = raíz del plugin. `<WORKSPACE>` = carpeta del proceso (SPEC.md §1).
Modela siempre el puntaje desde la figura del **proponente seleccionado** (proponente único,
consorcio o unión temporal) que recomendó `pp-proponente`, no desde un proponente fijo.

## Entradas (rutas exactas)

- `<WORKSPACE>/00-estado/ESTADO.md` — léelo PRIMERO: modalidad, presupuesto, cifras canónicas, P0, proponente seleccionado.
- `$PLUGIN/references/puntaje-formulas.md` — metodología: modalidad, factores, métodos de precio, pWin, punto marginal.
- `<WORKSPACE>/02-investigacion/00_ANALISIS_ESTRATEGICO.md` — criterios de evaluación con peso (del pliego).
- `<WORKSPACE>/02-investigacion/03_COMPETIDORES.md` — competidores probables y su perfil de puntaje.
- `<WORKSPACE>/02-investigacion/10_VALOR_AGREGADO.md` — ejes diferenciadores mapeados a criterios puntuables.
- `<WORKSPACE>/02-investigacion/11_GAP_PERFILES.md` — equipo disponible vs adicional puntuable.
- `$PLUGIN/references/roster/<empresa>.md` — ficha de capacidades de la(s) empresa(s) del proponente seleccionado.
- `$PLUGIN/references/perfiles-equipo.template.md` — inventario de perfiles del proponente.
- `<WORKSPACE>/01-pliego/` — pliego y adendas, para confirmar pesos y método de precio en runtime.

Si falta `00_ANALISIS_ESTRATEGICO.md` o `10_VALOR_AGREGADO.md`, dilo y no inventes pesos.
Cero hardcode de pesos, fórmulas o umbrales: confírmalos contra el pliego del proceso.
Datos del proponente: tomar del roster (`references/roster/<empresa>.md`) y de `perfiles-equipo.template.md`.

## Salidas (rutas exactas)

- `<WORKSPACE>/02-investigacion/12_MODELO_PUNTAJE.md` — entregable principal (estructura abajo).
- `<WORKSPACE>/00-estado/ESTADO.md` — actualiza: precio objetivo, brechas de puntaje P1/P2, próximo paso.

## Paso 1 — Determinar la modalidad

Confirma contra el pliego antes de modelar nada. Cambia toda la estrategia:

- **Concurso de méritos** (Decreto 1082/2015, consultoría): el precio **NO puntúa**. Se evalúa solo
  calidad/experiencia y se negocia el valor con el primero en orden de elegibilidad.
  - Estrategia 100 % técnica. No modeles precio. No malgastes esfuerzo ahí.
  - Recomendación a `pp-economica`: ofertar bajo el tope con utilidad sana; el precio no gana puntos.
- **Licitación pública / selección abreviada / mínima cuantía**: el precio **SÍ puntúa** con fórmula
  sorteada. Modelar el precio es decisivo (Pasos 4-5).
- **Contratación directa**: sin concurso de puntaje; si aplica, registra que no procede este modelo.

Registra la modalidad y la fuente (página/numeral del pliego) al inicio de `12_MODELO_PUNTAJE.md`.

## Paso 2 — Reconstruir la tabla de factores (pesos EXACTOS del pliego)

Extrae cada factor puntuable con su peso literal. No uses los rangos típicos de la KB como verdad:
son solo el inventario de familias a buscar. Familias recurrentes a confirmar:

- Técnico — calidad de la oferta (metodología, plan de trabajo, valor técnico ofrecido).
- Experiencia adicional sobre la habilitante (contratos extra certificados en RUP / certificaciones).
- Equipo de trabajo adicional / sobre-calificado (posgrados, años, certificaciones).
- Económico (precio) — solo si aplica la modalidad.
- Apoyo a la industria nacional (`Ley 816/2003`) — origen nacional, reciprocidad para extranjeros.
- Factor de calidad / sostenibilidad ambiental.
- Vinculación de personas con discapacidad (`Decreto 392/2018`).
- MiPyme / emprendimiento / mujer (según convocatoria; suele operar también en desempate).

Si el proceso usa **Documentos Tipo** de Colombia Compra Eficiente, confírmalo (puedes usar WebSearch
para verificar la versión vigente del Documento Tipo aplicable y su matriz de factores). La suma de
pesos debe cuadrar con el puntaje total del pliego; si no cuadra, márcalo `[VERIFICAR]`.

## Paso 3 — Proyectar nuestro puntaje por factor

Para cada factor, estima un rango **pesimista / base / optimista**, apoyado en evidencia:

- Técnico: qué tan completos quedan metodología y plan según `10_VALOR_AGREGADO.md`.
- Experiencia/equipo adicional: qué acredita hoy el proponente según `11_GAP_PERFILES.md`, el RUP y los CVs.
- Industria nacional, discapacidad, MiPyme, ambiental: marca **alcanzable / no alcanzable** con la
  evidencia disponible; si requiere un documento que no tenemos, va como brecha (Paso 6).

No subas un factor al optimista sin soporte. Cada celda con su fundamento en una columna de evidencia.

## Paso 4 — Valor esperado del puntaje económico

Solo si el precio puntúa. El método se **sortea** el día de evaluación; no optimices un solo método.

1. Identifica los métodos en juego según el pliego (media aritmética, media aritmética alta,
   media geométrica con/sin presupuesto, menor valor, selección por TRM).
2. Para una grilla de precios candidatos, calcula el puntaje bajo cada método y promédialos
   ponderando por su probabilidad de salir sorteado (uniforme si no hay otra señal).
3. Recomienda el **precio objetivo** que maximiza el puntaje económico esperado, no el que gana un
   método aislado. Casi nunca conviene la oferta más baja posible (solo gana "menor valor" y dispara
   riesgo de **oferta artificialmente baja** y utilidad negativa).
4. Respeta el piso seguro frente al umbral de baja anormal del pliego.

El precio objetivo es **insumo para `pp-economica`**, que cruza este puntaje con costos y utilidad.

## Paso 5 — pWin (probabilidad de quedar 1.º)

```
pWin ≈ P(quedar 1.º en orden de elegibilidad)
     = f(nuestro puntaje técnico esperado, distribución de competidores, puntaje económico esperado)
```

- Insumos: `03_COMPETIDORES.md` (perfil y puntaje probable de rivales), pesos del pliego, nuestro
  puntaje proyectado de los Pasos 3-4.
- Entrega un **rango** (pesimista / base / optimista), no un número único falsamente preciso.
- Declara los supuestos: cuántos oferentes esperamos, qué tan reñido el técnico, qué método de precio.
- En méritos, pWin depende solo del técnico y del orden de elegibilidad (sin precio).

## Paso 6 — Punto marginal más barato

Rankea cada criterio puntuable por **(puntos ganables ÷ esfuerzo/costo de conseguirlos)**:

- Puntos baratos: anexar un CV con posgrado ya disponible, acreditar un contrato extra ya en el RUP,
  marcar discapacidad/MiPyme si aplica, certificación que ya tenemos.
- Puntos caros: bajar el precio (sacrifica utilidad), certificación ambiental nueva, perfil a contratar.
- Output accionable y literal: **"para subir de X a Y puntos, lo más barato es A, B, C en ese orden"**.
- Cada acción con su dueño y, cuando aplique, fecha de cierre.

## Estructura de `12_MODELO_PUNTAJE.md`

1. Modalidad y fuente (méritos vs licitación) — implicación de una línea.
2. Tabla de factores con pesos exactos del pliego y suma verificada.
3. Puntaje proyectado por factor: pesimista / base / optimista + evidencia.
4. Puntaje económico: métodos sorteados, valor esperado, **precio objetivo recomendado**.
5. pWin en rango, con supuestos explícitos.
6. Ranking del punto marginal más barato (acciones priorizadas con dueño).
7. Brechas de puntaje P1/P2 (lo que falta acreditar) → también a `ESTADO.md`.

## Cierre

- Escribe `12_MODELO_PUNTAJE.md`.
- Actualiza `00-estado/ESTADO.md`: fase = F2 puntaje cerrado, precio objetivo, brechas P1/P2, próximo paso.
- Reporta al usuario: modalidad, pWin (rango), precio objetivo, top 3 acciones baratas.

Estilo: español, primera persona plural, frases cortas, verbo al inicio, bullets, sin emojis,
sin marketing, métricas concretas. Todo dato no confirmado va `[VERIFICAR]` con dueño y fecha.
