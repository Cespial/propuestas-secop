# Roster de proponentes — convención multi-empresa

> Directorio: `references/roster/`. Lo leen `pp-proponente`, `pp-elegibilidad`,
> `pp-experiencia`, `pp-equipo`, `pp-economica` y `pp-puntaje`. Cada empresa
> candidata a ser proponente vive aquí como una **ficha** de datos reales.

## Qué es esto

El consorcio ya no es un único par fijo. El roster es el **conjunto de empresas
candidatas** a presentarse a un proceso SECOP, sola o combinada con otra
(consorcio / unión temporal). Cada empresa se describe en **un archivo por
empresa**:

```
references/roster/
  README.md                  ← este archivo (la convención; único versionado por ahora)
  <slug-empresa>.md          ← una ficha por empresa candidata (datos reales)
```

El `<slug-empresa>` es el nombre comercial en minúsculas, sin tildes ni espacios,
con guiones: `empresa-a.md`, `empresa-b.md`, `aliada-ies.md`, etc.

## Cómo se usa el roster

`pp-proponente` lee **todas** las fichas del roster y, contra un pliego SECOP
concreto, hace dos cosas:

1. **Habilitantes** — verifica rol por rol (jurídico, financiero, técnico,
   experiencia, equipo mínimo, UNSPSC) cada empresa contra el requisito EXACTO
   del pliego. Marca cada empresa como habilitada / parcial / no habilitada y
   por qué.
2. **Figura y pWin** — recomienda la **mejor empresa y la mejor figura del
   proponente** (proponente único / consorcio / unión temporal), eligiendo la
   combinación que cumple los habilitantes con margen y maximiza la probabilidad
   de victoria (pWin) y el puntaje proyectado. En consorcio/UT define quién
   aporta qué habilitante y el porcentaje de participación sugerido.

Sin fichas, `pp-proponente` no tiene materia prima: el roster es su entrada.

## Cómo agregar una empresa

1. Copia la plantilla base:

   ```
   cp references/ficha-empresa.template.md references/roster/<slug-empresa>.md
   ```

2. Llena la ficha con **datos reales** de la empresa, tomados de documento fuente:
   - **Identificación** — razón social, NIT, representante legal, tamaño, CIIU.
   - **RUP** — clasificación UNSPSC, contratos inscritos, antigüedad, vigencia.
   - **EEFF** — indicadores financieros reales (liquidez, endeudamiento, capital
     de trabajo, patrimonio, K-residual) con año de corte.
   - **Experiencia** — contratos ejecutados con objeto, valor (en COP y SMMLV del
     año del contrato), cliente, fechas y certificación de respaldo.
   - **Equipo** — perfiles disponibles con pregrado, posgrado, años y
     certificaciones.
   - **Productos / diferenciadores** — capacidades técnicas únicas que sumen
     puntaje.

3. No inventes cifras. Todo dato sin documento que lo respalde queda marcado
   **`[VERIFICAR]`** (ver más abajo).

4. Guarda. La ficha ya entra al roster: `pp-proponente` la considerará en el
   siguiente proceso sin más configuración.

## Cómo actualizar una empresa

Cuando llegue documento nuevo (RUP renovado, EEFF del año en curso,
certificación de contrato, hoja de vida), edita la ficha de esa empresa:
recalcula los indicadores financieros con las cifras frescas, agrega los
contratos nuevos a experiencia, cierra los `[VERIFICAR]` que el documento ya
permita confirmar y actualiza la fecha de corte en la cabecera. La skill `pp-kb`
puede asistir en la ingesta y el recálculo.

## Marcador `[VERIFICAR]` — regla dura

Todo dato que no esté confirmado contra un documento fuente se escribe literal
como `[VERIFICAR]` (o `[VERIFICAR: <qué falta confirmar>]`). Nunca se reemplaza
un `[VERIFICAR]` con una estimación, un valor "razonable" ni un placeholder
silencioso. Solo se cierra cuando hay documento que lo respalde. `pp-proponente`
trata cualquier habilitante apoyado en un `[VERIFICAR]` como **no acreditado**
hasta confirmación, para no recomendar una figura sobre datos falsos.

## Trazabilidad del directorio

Hasta que se agreguen fichas reales, **este README es el único archivo
versionado** del roster. Las fichas con datos reales de empresas (NIT, EEFF,
contratos) son sensibles: se ignoran del control de versiones por defecto y se
agregan deliberadamente. El directorio se mantiene rastreable porque su
convención (esta) sí está versionada; el contenido sensible se incorpora cuando
exista y según la política de datos del consorcio.
