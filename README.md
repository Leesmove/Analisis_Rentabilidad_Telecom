# 📈 PROYECTO DE RENTABILIZACIÓN DE PLANES EN TELECOMUNICACIONES
### Simulador de LTV, CHURN y Estrategia de Pricing (Modelo para el Sector de Suscripciones)

**Por:** Hope Move | **Rol Simulado:** Analista de Rentabilización
**Objetivo:** Analizar la eficiencia de los planes de servicio (Básico, Intermedio, Premium) para identificar oportunidades de crecimiento sostenible y optimizar la estrategia de Pricing.

---

## 1. RESUMEN EJECUTIVO Y CONCLUSIÓN CLAVE

El análisis del Ratio **LTV (Lifetime Value) / CAC (Costo de Adquisición)** de la base de clientes simulada revela que existe un **problema de rentabilidad** en los productos de alto valor (Premium e Intermedio), impulsado por un Costo de Adquisición desproporcionadamente alto.

| Plan | LTV Estimado | CAC | **Ratio LTV/CAC** |
| :--- | :--- | :--- | :--- |
| **Básico** | $49.44 | $14.24 | **3.47** (SALUDABLE) |
| **Premium** | $148.84 | $58.97 | **2.52** (RIESGO) |
| **Intermedio** | $93.24 | $38.31 | **2.43** (RIESGO) |

**RECOMENDACIÓN ESTRATÉGICA:**

El Plan Premium no está justificando su inversión. Se debe reducir el CAC o incrementar el precio. Mi análisis de sensibilidad en Excel propone un ajuste inmediato en el Pricing:

> **🎯 Para alcanzar el umbral de rentabilidad (Ratio = 3.0), el Ingreso Promedio por Usuario (APRU) del Plan Premium debe incrementarse de $76.54 a [$90.26]**.

---

## 2. METODOLOGÍA Y ANÁLISIS DE CHURN

### KPIs Críticos
* **Tasa de Churn del Periodo:** **18.00%**
* **Vida Media del Cliente:** **5.6** períodos/meses

### Proceso Técnico
1.  **Extracción de Datos:** Utilización de **SQL** (MySQL) para consultar y segmentar la base de clientes por `Plan_Contratado` y `Estado` (Activo vs. Churn).
2.  **Cálculo del LTV:** Scripts de **Python/Pandas** (Ver `3_rentabilidad_analisis.py`) para calcular la Vida Media y proyectar el LTV, asumiendo un Margen Neto del 35%.

---

## 3. MODELADO FINANCIERO Y PRICING (ANÁLISIS DE SENSIBILIDAD)

Para demostrar el dominio en **Modelado Financiero y Pricing**, se utilizó la herramienta **Buscar Objetivo de Excel** para forzar un Ratio LTV/CAC de 3.0 en el Plan Premium, manteniendo el CAC actual.

* **Herramienta:** Archivo `4_pricing_sensibilidad.xlsx`
* **Decisión:** El nuevo precio requerido ($90.26) justifica un ajuste de tarifas o, alternativamente, nos obliga a reasignar presupuestos de adquisición de clientes costosos.

---

## 4. ARCHIVOS Y HERRAMIENTAS

| Archivo | Contenido | Herramienta |
| :--- | :--- | :--- |
| `3_rentabilidad_analisis.py` | Conexión, Churn, LTV, CAC y Ratio LTV/CAC. | Python, Pandas, MySQL Connector |
| `4_pricing_sensibilidad.xlsx` | Modelo de sensibilidad de precios, Buscar Objetivo. | Excel Avanzado |
| `bd_telecom_data.csv` | Datos simulados de clientes. | SQL/MySQL Workbench |
