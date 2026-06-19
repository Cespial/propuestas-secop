# Ficha de empresa — PLANTILLA (vacía)

> **NOTA DE USO:** Esta es la plantilla genérica del ground-truth de capacidades de **UNA** empresa del roster. **Duplica este archivo en `references/roster/<empresa>.md`, una por empresa; `pp-proponente` las lee todas** para evaluar elegibilidad, armar la figura del proponente y optimizar experiencia/equipo/económica.
>
> - NO sembrar con ninguna empresa real en esta plantilla: solo placeholders `[CAMPO]`.
> - En cada copia, reemplaza los `[CAMPO]` con datos verificados y resuelve los marcadores `[VERIFICAR]` con la fuente documental (RUP, Cámara de Comercio, EEFF, certificaciones).
> - Convierte SIEMPRE valores monetarios históricos a **SMMLV del año** del contrato/indicador (deja la cifra en COP y el equivalente en SMMLV con el año usado).
> - Todo dato sin soporte documental se marca `[VERIFICAR]` hasta cerrarse (lo cierra `pp-kb`).

---

## 1. Identificación

| Campo | Valor |
|---|---|
| Razón social | `[CAMPO]` |
| Nombre comercial / marca | `[CAMPO]` |
| NIT (con dígito de verificación) | `[CAMPO]` |
| Tipo societario (S.A.S. / S.A. / Ltda. / E.U. / …) | `[CAMPO]` |
| Matrícula mercantil (CCB u otra cámara) | `[CAMPO]` |
| Cámara de comercio que matricula | `[CAMPO]` |
| Fecha de constitución | `[CAMPO]` `[VERIFICAR]` |
| Vigencia de la sociedad | `[CAMPO]` |
| Domicilio principal (ciudad / departamento) | `[CAMPO]` |
| Dirección de notificación | `[CAMPO]` |
| Correo electrónico oficial / SECOP II | `[CAMPO]` |
| Teléfono | `[CAMPO]` |
| Tamaño empresarial (micro / pequeña / mediana / grande) | `[CAMPO]` `[VERIFICAR]` |

### Representación legal

| Campo | Valor |
|---|---|
| Representante legal (nombre) | `[CAMPO]` |
| Documento de identidad | `[CAMPO]` |
| Tipo de representación / facultades | `[CAMPO]` |
| Límite de cuantía sin autorización de junta | `[CAMPO]` `[VERIFICAR]` |
| ¿Requiere autorización de junta/asamblea para esta cuantía? | `[CAMPO]` |
| Suplentes del representante legal | `[CAMPO]` |

### Actividad económica (CIIU)

| Código CIIU | Descripción | Principal / Secundaria |
|---|---|---|
| `[CAMPO]` | `[CAMPO]` | Principal |
| `[CAMPO]` | `[CAMPO]` | Secundaria |
| `[CAMPO]` | `[CAMPO]` | Secundaria |

> Objeto social (extracto literal del certificado de existencia): `[CAMPO]` `[VERIFICAR]`

---

## 2. RUP (Registro Único de Proponentes)

| Campo | Valor |
|---|---|
| ¿Inscrito y vigente en RUP? | `[CAMPO]` `[VERIFICAR]` |
| Número de inscripción RUP | `[CAMPO]` |
| Fecha de renovación / vigencia | `[CAMPO]` `[VERIFICAR]` |
| Cámara de comercio que expide | `[CAMPO]` |
| Número de contratos ejecutados registrados | `[CAMPO]` |
| Valor total experiencia (SMMLV) | `[CAMPO]` `[VERIFICAR]` |
| Mayor contrato registrado (SMMLV) | `[CAMPO]` |

### Clasificación UNSPSC registrada

| Código UNSPSC | Segmento / Familia / Clase | Descripción |
|---|---|---|
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |

### Capacidad de contratación (indicadores RUP)

| Indicador | Valor (SMMLV) | Año de corte EEFF | Fuente |
|---|---|---|---|
| K de contratación (capacidad de contratación) | `[CAMPO]` | `[CAMPO]` | RUP `[VERIFICAR]` |
| Capacidad residual / K residual | `[CAMPO]` | `[CAMPO]` | `[VERIFICAR]` |
| Capacidad organizacional | `[CAMPO]` | `[CAMPO]` | `[VERIFICAR]` |

---

## 3. Indicadores financieros

> Tomados del RUP / EEFF con corte a `[CAMPO]` `[VERIFICAR]`. Indicar año de corte porque el pliego suele exigir EEFF del último año fiscal.

| Indicador | Fórmula | Valor | Cumple umbral pliego |
|---|---|---|---|
| Índice de liquidez | Activo corriente / Pasivo corriente | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| Índice de endeudamiento | Pasivo total / Activo total | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| Razón de cobertura de intereses | Utilidad operacional / Gastos de intereses | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| Capital de trabajo | Activo corriente − Pasivo corriente | `[CAMPO]` (COP) / `[CAMPO]` (SMMLV) | `[CAMPO]` |
| Patrimonio | Activo total − Pasivo total | `[CAMPO]` (COP) / `[CAMPO]` (SMMLV) | `[CAMPO]` |

| Indicadores de capacidad organizacional | Fórmula | Valor |
|---|---|---|
| Rentabilidad del patrimonio | Utilidad operacional / Patrimonio | `[CAMPO]` `[VERIFICAR]` |
| Rentabilidad del activo | Utilidad operacional / Activo total | `[CAMPO]` `[VERIFICAR]` |

> Cifras base EEFF (para recálculo por `pp-kb`):
> - Activo corriente: `[CAMPO]` · Activo total: `[CAMPO]`
> - Pasivo corriente: `[CAMPO]` · Pasivo total: `[CAMPO]`
> - Patrimonio: `[CAMPO]` · Utilidad operacional: `[CAMPO]` · Gastos de intereses: `[CAMPO]`

---

## 4. Experiencia acreditable

> Cada contrato debe poder soportarse con certificación / acta de liquidación. Valor convertido a SMMLV del año de terminación. Indicar UNSPSC para mapear "objeto similar" del pliego.

| # | Objeto del contrato | Contratante | Valor (COP) | Valor (SMMLV) | Año (SMMLV) | UNSPSC | ¿Certificado? | Fuente |
|---|---|---|---|---|---|---|---|---|
| 1 | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| 2 | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| 3 | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| … | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |

- Total experiencia acreditable (SMMLV): `[CAMPO]` `[VERIFICAR]`
- Contratos con objeto afín a contratación estatal / IA / legaltech / `[sector objetivo]`: `[CAMPO]`

---

## 5. Equipo disponible

> El detalle de hojas de vida vive en los perfiles. Ver **`perfiles-equipo.template.md`** (duplicar por persona, igual que esta ficha). Aquí solo el inventario resumido que aporta esta empresa.

| Rol / perfil | Persona | Pregrado | Posgrado | Años exp. | Certificaciones | Ficha de perfil |
|---|---|---|---|---|---|---|
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `perfiles-equipo.template.md → [archivo]` |
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |

---

## 6. Capacidades técnicas diferenciadoras

> Lo que esta empresa aporta que la separa de un competidor genérico. Ancla cada capacidad en evidencia (producto, propiedad intelectual, infraestructura, alianza, certificación).

- `[CAMPO]` — evidencia: `[CAMPO]` `[VERIFICAR]`
- `[CAMPO]` — evidencia: `[CAMPO]` `[VERIFICAR]`
- `[CAMPO]` — evidencia: `[CAMPO]` `[VERIFICAR]`

| Producto / activo | Descripción | Estado (prod / piloto / I+D) | ¿Propiedad / licencia? |
|---|---|---|---|
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |
| `[CAMPO]` | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |

| Certificaciones / estándares | Alcance | Vigencia |
|---|---|---|
| `[CAMPO]` (ISO / NTC / …) | `[CAMPO]` | `[CAMPO]` `[VERIFICAR]` |

---

## 7. Figura preferida del proponente

| Campo | Valor |
|---|---|
| Figura preferida | `[ ] Proponente único   [ ] Líder de consorcio   [ ] Miembro de consorcio   [ ] Líder UT   [ ] Miembro UT` |
| % de participación deseado (si consorcio/UT) | `[CAMPO]` |
| Rol que asume en la ejecución | `[CAMPO]` |
| Aporta a los habilitantes (experiencia / financiero / técnico) | `[CAMPO]` |
| Restricciones / inhabilidades conocidas | `[CAMPO]` `[VERIFICAR]` |
| Razón estratégica de la figura | `[CAMPO]` |

---

## 8. Control de fuentes y vigencia

| Documento fuente | Fecha de expedición | Vigencia / corte | ¿En archivo? |
|---|---|---|---|
| Certificado de existencia y representación legal | `[CAMPO]` | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| RUP | `[CAMPO]` | `[CAMPO]` `[VERIFICAR]` | `[CAMPO]` |
| Estados financieros (último año) | `[CAMPO]` | `[CAMPO]` | `[CAMPO]` |
| Certificaciones de experiencia | `[CAMPO]` | — | `[CAMPO]` |
| RUT | `[CAMPO]` | — | `[CAMPO]` |

> Marcadores `[VERIFICAR]` pendientes de cierre: cuéntalos y resuélvelos con `pp-kb` antes de usar esta ficha en un gate de elegibilidad.
