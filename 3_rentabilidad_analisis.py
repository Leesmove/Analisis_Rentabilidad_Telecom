import mysql.connector
import pandas as pd

# --- 1. CONFIGURACIÓN DE CONEXIÓN ---
config = {
    'user': 'root', 
    'password': 'Hopemove07*', # ¡Reemplaza con tu contraseña!
    'host': '127.0.0.1',
    'database': 'bd_rentabilidad_telecom'
}

# --- 2. CONECTAR Y EXTRAER DATOS ---
try:
    conn = mysql.connector.connect(**config)
    
    # Consulta SQL para extraer los datos necesarios para LTV/CAC
    query = """
    SELECT 
        Plan_Contratado, 
        Ingreso_Mensual, 
        Costo_Adquisicion, 
        Fecha_Inicio,
        Fecha_Fin,
        Canal_Adquisicion
    FROM 
        clientes_telecom;
    """
    
    # Leer los datos directamente en un DataFrame de Pandas (vital para el análisis)
    df = pd.read_sql(query, conn)
    
    # CERRAR CONEXIÓN
    conn.close()
    
    print("Conexión exitosa y datos cargados en DataFrame de Pandas.")
    print(df.head())

except mysql.connector.Error as err:
    print(f"Error de conexión a MySQL: {err}")

    # (Continúa tu archivo rentabilidad_analisis.py)

# --- 1. PREPARACIÓN DE DATOS Y MANEJO DE ERRORES (Inicia en la línea ~40) ---

import numpy as np # Asegúrate de que numpy esté importado si no lo hiciste arriba

# Corregir problema de codificación ('BÃ¡sico' -> 'Básico')
# Nota: Si tienes más problemas de codificación, repite esta línea para corregirlos.
df['Plan_Contratado'] = df['Plan_Contratado'].str.replace('BÃ¡sico', 'Básico')

# Convertir las columnas de fecha a tipo datetime (IMPORTANTE para calcular la vida del cliente)
# 'coerce' asigna NaT (Not a Time) si el valor es None (clientes activos)
df['Fecha_Inicio'] = pd.to_datetime(df['Fecha_Inicio'], errors='coerce')
df['Fecha_Fin'] = pd.to_datetime(df['Fecha_Fin'], errors='coerce')

# Definir el estado del cliente (Activo o Churn)
# Esto es la base para calcular la tasa de Churn.
df['Estado'] = np.where(df['Fecha_Fin'].isnull(), 'Activo', 'Churn')

print("\n--- 1. Datos limpios y listos para métricas ---")
print("Segmentos de Plan corregidos:", df['Plan_Contratado'].unique())

# --- 2. CÁLCULO DE CHURN Y VIDA MEDIA ---

# 1. Calcular la Tasa de Churn del periodo simulado
clientes_totales = len(df)
clientes_churn = df[df['Estado'] == 'Churn'].shape[0]

# Tasa de Churn (porcentaje de clientes que abandonaron)
tasa_churn = clientes_churn / clientes_totales 

# Parámetro de Negocio: Margen Operativo (ej. 35% después de costos de servicio en telecom)
MARGEN_NETO = 0.35 

# Calcular la Vida Media del Cliente (en períodos/meses: 1 / Tasa_Churn)
vida_media_cliente = 1 / tasa_churn if tasa_churn > 0 else 999 

print("\n--- 2. Tasa de Churn y Vida Media ---")
print(f"Tasa de Churn del período: {tasa_churn:.2%}")
print(f"Vida Media Estimada (en períodos): {vida_media_cliente:.1f}")

# --- 3. CÁLCULO DE LTV y RATIO LTV/CAC ---

# 1. Calcular el Ingreso Promedio Mensual por Cliente (APRU)
ingreso_promedio_plan = df.groupby('Plan_Contratado')['Ingreso_Mensual'].mean().reset_index()
ingreso_promedio_plan.rename(columns={'Ingreso_Mensual': 'APRU'}, inplace=True)

# 2. Calcular el LTV Promedio por Plan (Fórmula: APRU * Vida Media * Margen Neto)
ingreso_promedio_plan['LTV_Estimado'] = ingreso_promedio_plan['APRU'] * vida_media_cliente * MARGEN_NETO

# 3. Calcular el CAC Promedio por Plan (Costo de Adquisición)
cac_promedio_plan = df.groupby('Plan_Contratado')['Costo_Adquisicion'].mean().reset_index()
cac_promedio_plan.rename(columns={'Costo_Adquisicion': 'CAC'}, inplace=True)

# 4. Unir y calcular el RATIO LTV/CAC (Indicador de Rentabilidad)
rentabilidad = pd.merge(ingreso_promedio_plan, cac_promedio_plan, on='Plan_Contratado')
rentabilidad['LTV_CAC_Ratio'] = rentabilidad['LTV_Estimado'] / rentabilidad['CAC']

# **RESULTADO EJECUTIVO CRÍTICO (para la entrevista):**
print("\n--- 3. RESULTADO DE RENTABILIDAD POR PLAN ---")
# Mostrar el resultado ordenado por el Ratio, el más rentable primero
print(rentabilidad.sort_values(by='LTV_CAC_Ratio', ascending=False))

