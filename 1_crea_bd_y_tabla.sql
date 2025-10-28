-- 1. Crear la base de datos (contenedor del proyecto)
CREATE DATABASE bd_rentabilidad_telecom;

-- 2. Indicar a MySQL que use esta base de datosclientes_telecom
USE bd_rentabilidad_telecom;

-- 3. Crear la tabla de clientes
CREATE TABLE Clientes_Telecom (
    ID_Cliente INT PRIMARY KEY,
    Plan_Contratado VARCHAR(50) NOT NULL,
    Fecha_Inicio DATE NOT NULL,
    Fecha_Fin DATE,          
    Ingreso_Mensual DECIMAL(10, 2) NOT NULL,
    Costo_Adquisicion DECIMAL(10, 2) NOT NULL,
    Canal_Adquisicion VARCHAR(50),
    Uso_Datos_GB DECIMAL(10, 2),
    Riesgo_Churn VARCHAR(20)
);