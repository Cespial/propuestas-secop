# KB — Economía de la propuesta: costeo, AIU, impuestos y deducciones

> Lo consume `pp-economica`. Metodología estable. Los valores volátiles (SMMLV,
> tarifas de impuestos vigentes) NO se hardcodean: la skill los confirma en runtime
> contra fuente oficial y los marca con fecha de consulta. Cero invención de cifras.

## 1. Regla de oro

- **Nunca superar el presupuesto oficial.** Exceder el tope es causal de rechazo directa.
- **Modelar el neto, no el bruto.** Las deducciones estatales (estampillas, contribuciones,
  retenciones) recortan el ingreso real. Una utilidad nominal del 10 % puede quedar negativa
  tras estampillas territoriales. Costear sobre el valor que efectivamente se recibe.
- **Toda cifra con fuente y fecha.** Valor no confirmado → `[VERIFICAR]`.

## 2. Estructura de costos (consultoría / servicios)

Dos esquemas según lo que pida el pliego:

### Esquema A — Costos directos + factor multiplicador (consultoría)

```
Costo total = Σ (costos directos de personal) × factor multiplicador
            + costos directos no personal (reembolsables)
```

- **Costos directos de personal:** por cada perfil → tarifa mensual × dedicación (%) × n.º de meses.
- **Factor multiplicador (FM):** cubre prestaciones, overhead/administración y utilidad. Típico
  en consultoría 1,8–2,5 (confirmar contra el sector y el pliego). Desglosarlo es buena práctica.
- **Costos directos no personal (reembolsables):** viáticos, transporte, talleres, equipos,
  software, licencias, impresiones, pólizas. Se presupuestan al costo, sin utilidad.

### Esquema B — AIU (más común en obra; algunos servicios lo exigen)

```
Valor oferta = Costo directo + A (Administración) + I (Imprevistos) + U (Utilidad)
```

- **A — Administración:** gastos indirectos (dirección, oficina, pólizas, overhead). Típico 5–15 %.
- **I — Imprevistos:** colchón de riesgo. Típico 1–5 %.
- **U — Utilidad:** margen. Típico 5–10 %.
- El IVA en contratos con AIU suele liquidarse **solo sobre la Utilidad** (servicios gravados con AIU,
  art. 462-1 E.T.) — confirmar régimen del objeto. En consultoría pura el IVA es sobre el valor total.

## 3. Impuestos y deducciones (modelar todas las aplicables)

Confirmar tarifas vigentes en runtime (fuente: Estatuto Tributario, acuerdo municipal del lugar
de ejecución, pliego). Listado de las que típicamente aplican en contratación estatal:

| Concepto | Base | Quién soporta | Nota |
|---|---|---|---|
| IVA | Valor del servicio gravado | Lo cobra el contratista, lo paga el contratante | Servicios excluidos/exentos según objeto. `[VERIFICAR tarifa]` |
| Retención en la fuente (renta) | Pago | Se descuenta al contratista | Servicios/consultoría: tarifa según concepto. `[VERIFICAR]` |
| ReteIVA | IVA facturado | Se descuenta al contratista | Porcentaje del IVA |
| ICA (Industria y Comercio) | Ingresos en el municipio | Contratista | Tarifa por mil según municipio y actividad. `[VERIFICAR acuerdo municipal]` |
| ReteICA | Pago | Se descuenta | Municipal |
| Estampillas territoriales | Valor del contrato | **Descontadas del pago al contratista** | Pro-Universidad, Pro-Cultura, Pro-Adulto Mayor, Pro-Hospital, etc. Suman 1–3 % c/u; pueden acumular 5–10 % en contratación departamental/municipal. `[VERIFICAR ordenanza/acuerdo]` |
| Contribución especial obra pública (Ley 1106) | Valor del contrato de obra | Contratista | 5 % en obra pública. Confirmar si el objeto aplica |
| Aporte FONSECON / seguridad | Según norma | — | Casos específicos |
| GMF (4×1000) | Movimientos financieros | Contratista | Costo financiero menor, modelarlo |
| Seguridad social / parafiscales | Nómina del personal | Contratista | Verificar pago al día (habilitante) |
| Pólizas y garantías | Valor del contrato | Contratista | Seriedad (10 % típico), cumplimiento, calidad, salarios, RCE. Costo de prima |

**Cálculo del neto:** `Ingreso neto = Valor oferta − IVA trasladado − Σ deducciones del pago`.
Modelar el flujo para confirmar que la utilidad sobrevive a las deducciones.

## 4. SMMLV (fetch en runtime)

- **SMMLV:** usar el del año del proceso. Referencia: SMMLV 2025 = COP 1.423.500 (+ auxilio de
  transporte). **Confirmar el valor del año del proceso** (decreto de salario mínimo) en runtime
  antes de usarlo; marcar con fecha. Muchos umbrales del pliego (experiencia, capacidad financiera)
  se expresan en SMMLV (RUP, Decreto 1082/2015). `[VERIFICAR a runtime]`.

## 5. Salidas que produce `pp-economica`

- `04-propuesta/economica/desglose_costos.xlsx` — costos por perfil-mes + reembolsables + impuestos.
- `04-propuesta/economica/modelo_economico.md` — supuestos, FM o AIU, tope vs presupuesto oficial,
  neto tras deducciones, margen real, sensibilidad de precio.
- Cifras canónicas económicas → `00-estado/ESTADO.md` (valor de oferta, utilidad real, % del tope).

Coordina con `pp-puntaje`: el precio de oferta se decide para maximizar el puntaje económico
esperado sin sacrificar la utilidad mínima. Ver `references/puntaje-formulas.md`.
