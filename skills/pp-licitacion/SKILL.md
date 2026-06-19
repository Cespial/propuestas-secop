---
name: pp-licitacion
description: "Orquestador del pipeline ultra-exhaustivo para presentarse a una convocatoria pública en SECOP II. Ejecuta las 4 fases del PLAYBOOK por pasos con selección del proponente (empresa + figura), gate de elegibilidad GO/NO-GO, inteligencia competitiva, investigación profunda, valor agregado, análisis de perfiles, matriz de auditoría, producción con flota de redactores, triangulación adversarial de datos y conclusiones, QA multicapa y cierre para portal. Úsala cuando el usuario quiera presentarse a, evaluar si puede ir a, o construir una propuesta para una licitación/convocatoria/pliego."
---

# pp-licitacion — Orquestador

Pipeline end-to-end para convocatorias públicas en SECOP II. Operacionaliza `references/PLAYBOOK.md`.
Lee siempre primero `references/SPEC.md` (contrato de carpetas, fases y salidas).

## Invocación — insumos mínimos

- **Convocante** (entidad estatal del orden nacional o territorial, gobernación, alcaldía, etc.)
- **Proceso / id** (número de proceso SECOP II)
- **Fuente del pliego**: URL del proceso en SECOP II, PDF, o carpeta con documentos
- **Deadline**: fecha absoluta `YYYY-MM-DD` (convertir cualquier deadline relativo)
- **Presupuesto oficial** (si se conoce)

Si falta la fuente del pliego o el deadline, pregunta UNA vez. No avances sin pliego:
todo el pipeline se calibra contra los requisitos extraídos.

Si el deadline es **<48h**, anúncialo PRIMERO y propón ruta crítica reducida antes de empezar.

## Setup del workspace

Resuelve el WORKSPACE según `SPEC.md §1` y crea la estructura canónica:

```bash
mkdir -p "<WORKSPACE>"/{00-estado,01-pliego,02-investigacion,03-matriz,05-anexos/firmar,scripts,out}
mkdir -p "<WORKSPACE>/04-propuesta"/{sections,assets/diagramas}
cp "$PLUGIN/references/templates/"{styles.css,assemble.py,build_pdf.py,generar_matriz_cumplimiento.template.py} "<WORKSPACE>/scripts/" 2>/dev/null
mv <pliego-original> "<WORKSPACE>/01-pliego/"
```

Crea `00-estado/ESTADO.md` con: convocante, proceso, deadline absoluto, presupuesto oficial,
proponente seleccionado (empresa + figura), fase actual, veredicto de elegibilidad (pendiente),
cifras canónicas, P0 abiertos, próximo paso.

## Secuencia de fases

Ejecuta las skills en orden. Cada una lee y actualiza `00-estado/ESTADO.md`.
**No avances de fase sin cerrar los P0 de la anterior.**

### F0.5 · Selección del proponente

0.5. **`pp-proponente`** — elige desde QUÉ empresa (o figura: proponente único / consorcio /
   unión temporal) presentarse, ANTES de evaluar cumplimiento. Lee el roster de fichas
   (`references/roster/*.md`, una ficha por empresa) y recomienda el proponente cuyas capacidades
   mejor encajan con el pliego. Fija en `ESTADO.md` la empresa o figura elegida; todo el resto del
   pipeline asume **el proponente que recomendó `pp-proponente`**.

### F1 · Descubrimiento

1. **`pp-elegibilidad`** — lectura forense del pliego + dictamen de la figura del proponente.
   Produce veredicto **GO / NO-GO / GO-CONDICIONADO**.
   - Si **NO-GO**: DETENTE. Reporta la causal de rechazo concreta y termina. No corras nada más.
   - Si **GO-CONDICIONADO**: lista las condiciones P0 y confírmalas con el usuario antes de seguir.
2. **`pp-inteligencia`** — cliente, beneficiario, competidores, decisor (fan-out paralelo).
3. **`pp-investigacion-profunda`** — dimensiones de mayor profundidad vía `/deep-research`.

### F2 · Alineación

4. **`pp-valor-agregado`** — ejes diferenciadores mapeados a criterios puntuables (usa KB de capacidades del proponente).
4b. **`pp-puntaje`** — modela la fórmula de evaluación, valor esperado del puntaje económico,
    pWin, y el punto marginal más barato. Define el precio objetivo. (Si es concurso de méritos
    sin precio, la estrategia es 100 % técnica.)
5. **`pp-equipo`** — brecha de perfiles + CV-anexos + puntaje por equipo adicional.
5b. **`pp-experiencia`** — acredita la experiencia habilitante: set óptimo de contratos del
    RUP/certificaciones vs el requisito (SMMLV, UNSPSC, antigüedad). Gap habilitante = P0.
6. **`pp-matriz`** — matriz de auditoría + cumplimiento (Excel) + riesgos contractuales (Dto. 1082/2015).

Cierra los bloqueantes P0 (figura jurídica, aliado, UNSPSC, financiero, equipo, garantía de seriedad)
antes de redactar. Es anti-patrón empezar la redacción con P0 abiertos.

### F3 · Producción

7. **`pp-propuesta`** — flota de redactores en paralelo (HTML por secciones + diagramas SVG).
7b. **`pp-economica`** — propuesta económica: costos, AIU/factor, impuestos y deducciones, tope
    vs presupuesto oficial, precio que maximiza el puntaje económico esperado. Toma el precio
    objetivo de `pp-puntaje`.
7c. **`pp-anexos`** — genera el paquete documental (carta de presentación, documento de consorcio o
    unión temporal, manifestaciones, formato de experiencia, compromisos) desde el KB del proponente;
    firmables a `05-anexos/firmar/`.
8. **`pp-pulido`** — QA editor jefe (capa 3) + lente de causal de rechazo.
9. **`pp-triangulacion`** — verificación adversarial de datos, conclusiones y vigencia normativa.
9b. **`pp-red-team`** — evaluador hostil: recorre causales de rechazo. Veredicto enviable /
    causal abierta. Toda causal de riesgo alto es P0 y **bloquea el cierre**.

### F4 · Cierre

10. **`pp-cierre`** — 7 capas de QA, build PDF/A, matriz Excel final, checklist pre-envío SECOP II,
    ZIP de entregables (sin dossiers internos), resumen WhatsApp. No empaca con causal de
    rechazo de riesgo alto abierta (de `pp-red-team`).

## Ciclo extendido (fuera del pipeline lineal)

- **`pp-radar`** — ANTES de todo: rastrea oportunidades en SECOP II y recomienda a cuáles entrar (luego `pp-proponente` y `pp-elegibilidad`).
- **`pp-observaciones`** — si el proceso está en proyecto de pliego: moldea requisitos, detecta pliego-sastre, vigila adendas.
- **`pp-subsanacion`** — DESPUÉS de enviar: responde subsanaciones y observa el informe de evaluación (defiende/cuestiona).
- **`pp-postmortem`** — tras el resultado: analiza proyección vs real y propone mejoras al PLAYBOOK/KB.
- **`pp-kb`** — mantenimiento del plugin: refresca el roster con RUP/EEFF/CV nuevos y recalcula indicadores (no opera sobre un proceso).

## Reglas del orquestador

- **Selección primero**: ningún paso 1+ corre sin que `pp-proponente` haya fijado la empresa/figura en `ESTADO.md`.
- **Gate duro**: ningún paso 2+ corre sin GO/GO-CONDICIONADO de `pp-elegibilidad`.
- **Estado vivo**: tras cada skill, refleja en `ESTADO.md` qué se cerró y qué quedó P0.
- **Cifras canónicas**: una sola fuente de verdad; declararlas en ESTADO.md y reusarlas.
- **Modo express (<48h)**: salta dimensiones de menor peso en pasos 2-3, narrativa más corta,
  y avisa explícitamente qué se recortó.
- **Reanudable**: si el workspace ya existe, lee `ESTADO.md` y continúa desde la fase pendiente.
- Reporta al usuario al cerrar cada fase, no solo al final. Tono sobrio (sin emojis, bullets).
