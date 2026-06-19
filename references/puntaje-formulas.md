# KB — Fórmulas de puntaje y modelo de probabilidad de victoria

> Lo consume `pp-puntaje` (y lo usan `pp-valor-agregado`, `pp-economica`). Metodología
> estable; los pesos exactos y la fórmula activa SIEMPRE se confirman contra el pliego
> específico y sus Documentos Tipo. Cero supuestos sobre el método sin leer el pliego.

## 1. Primero: ¿el precio se evalúa?

- **Concurso de méritos** (Decreto 1082/2015, consultoría): por regla **el precio NO otorga puntaje**.
  Se evalúa solo calidad/experiencia y se negocia el valor con el primero en orden de elegibilidad.
  Aquí la estrategia es 100 % técnica. No malgastar esfuerzo modelando precio.
- **Licitación pública / selección abreviada / mínima cuantía:** el precio SÍ puntúa, con una fórmula
  sorteada. Modelar el precio es decisivo.

Confirmar la modalidad ANTES de modelar. Es el primer dato que cambia toda la estrategia.

## 2. Factores de puntaje típicos (licitación / méritos según aplique)

Leer el pliego para los pesos exactos. Familias recurrentes:

| Factor | Rango típico | Cómo se gana |
|---|---|---|
| Económico (precio) | 0–N pts (no aplica en méritos) | Fórmula sorteada (sección 3) |
| Técnico — calidad de la oferta | alto | Metodología, plan, valor técnico ofrecido |
| Experiencia adicional (sobre la habilitante) | medio | Contratos extra certificados |
| Equipo de trabajo adicional / sobre-calificado | medio | Posgrados, años, certificaciones por encima del mínimo |
| Apoyo a la industria nacional (Ley 816) | hasta ~10–20 % | Bienes/servicios de origen nacional; reciprocidad para extranjeros |
| Factor de calidad / sostenibilidad ambiental | bajo–medio | Certificaciones, prácticas ambientales |
| Vinculación de personas con discapacidad (Dto. 392/2018) | 1 % | Acreditar planta con ≥ mínimo legal |
| MiPyme / emprendimiento / mujer | variable | Según convocatoria y desempate |

## 3. Métodos de evaluación del precio (Documentos Tipo — se sortea uno)

En procesos regidos por Documentos Tipo de Colombia Compra Eficiente, el método de asignación del
puntaje económico se **sortea el día de la evaluación** entre varios. Modelar el **valor esperado del
puntaje** sobre todos los métodos posibles, ponderado por su probabilidad (uniforme si no hay otra
señal). Métodos recurrentes:

1. **Media aritmética** — promedio de ofertas válidas; mayor puntaje a la más cercana a la media.
2. **Media aritmética alta** — promedio entre la media y el presupuesto oficial.
3. **Media geométrica** (con o sin presupuesto oficial) — premia agruparse cerca de la geométrica.
4. **Menor valor** — mayor puntaje a la oferta más baja válida.
5. **TRM** — algunos sortean usando decimales de la TRM para escoger el método.

Implicación estratégica: como el método se sortea, **el precio óptimo es el que maximiza el puntaje
esperado a través de los métodos**, no el que gana un método concreto. Casi nunca conviene la
oferta más baja posible (solo gana en "menor valor" y arriesga "oferta artificialmente baja").

## 4. Oferta artificialmente baja

Si el precio cae bajo el umbral del pliego, la entidad puede pedir explicación y rechazar si no se
justifica. Modelar el piso seguro. Una oferta demasiado baja es a la vez riesgo de rechazo y de
utilidad negativa (ver `economia-aiu-impuestos.md`).

## 5. Modelo de probabilidad de victoria (pWin)

```
pWin ≈ P(quedar 1.º en orden de elegibilidad)
     = f(puntaje técnico esperado del proponente seleccionado, distribución de puntajes
         de competidores, puntaje económico esperado sobre los métodos sorteados)
```

Insumos: dossier de competidores (`02-investigacion/03_COMPETIDORES.md`), criterios y pesos del
pliego, el puntaje técnico proyectado del proponente seleccionado (de `pp-valor-agregado` y
`pp-equipo`). Producir un rango (pesimista / base / optimista), no un número único falsamente preciso.

## 6. Punto marginal más barato (priorización de esfuerzo)

Rankear cada criterio puntuable por **(puntos ganables ÷ esfuerzo/costo de conseguirlos)**:

- Identificar dónde se están dejando puntos sobre la mesa con bajo costo (ej. anexar un CV con
  posgrado ya disponible, acreditar un contrato extra ya inscrito en el RUP del proponente, marcar
  discapacidad si aplica).
- Señalar los puntos caros (ej. bajar el precio sacrifica utilidad; certificación ambiental nueva).
- Output accionable: "para subir de X a Y puntos, lo más barato es A, B, C en ese orden".

## 7. Salidas que produce `pp-puntaje`

- `02-investigacion/12_MODELO_PUNTAJE.md` — modalidad, tabla de factores con pesos del pliego,
  puntaje proyectado por factor, valor esperado del puntaje económico sobre los métodos, pWin
  (rango), y ranking del punto marginal más barato.
- Recomendación de precio objetivo → insumo para `pp-economica`.
- Brechas de puntaje P1/P2 → `00-estado/ESTADO.md`.
