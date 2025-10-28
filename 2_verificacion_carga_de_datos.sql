USE bd_rentabilidad_telecom;

-- 1. Muestra las primeras 20 filas para confirmar que los datos se cargaron y están correctos.
SELECT 
    ID_Cliente, 
    Plan_Contratado, 
    Ingreso_Mensual, 
    Costo_Adquisicion 
FROM 
    clientes_telecom 
LIMIT 20;

-- 2. Confirma cuántos clientes están ACTIVO (Fecha_Fin es NULL) y cuántos hicieron CHURN (Fecha_Fin tiene una fecha).
SELECT 
    CASE 
        WHEN Fecha_Fin IS NULL THEN 'ACTIVO' 
        ELSE 'CHURN' 
    END AS Estado_Cliente,
    COUNT(ID_Cliente) AS Total_Clientes
FROM 
    clientes_telecom
GROUP BY 
    Estado_Cliente;