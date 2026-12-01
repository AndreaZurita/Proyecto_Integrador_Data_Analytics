-- ============================================================
-- PROYECTO INTEGRADOR DE DATA ANALYTICS
-- COMERCIAL ANDINA S.A.
-- ============================================================
-- Autora: Andrea Natali Zurita Nunez
-- Clase 3: SQL para Analisis de Datos
-- Herramienta: DB Browser for SQLite
-- Base de datos: Comercial_Andina.db
-- Fecha de corte financiero: 23/11/2026
--
-- Objetivo: Analizar las ventas, costos, pagos y cuentas por cobrar.
-- Tablas: Clientes, Productos, Ventas y Pagos.
-- Los importes de origen son textos con dolar y punto de miles.
-- ============================================================


-- ============================================================
-- PASO 3: CONSULTAS BASICAS - SELECT Y FROM
-- ============================================================


-- Mostrar todos los clientes.
-- El asterisco (*) selecciona todas las columnas.

SELECT *
FROM Clientes;


-- Mostrar todos los registros de ventas.

SELECT *
FROM Ventas;


-- Mostrar el nombre y la ciudad de cada cliente.

SELECT
    Nombre_Cliente,
    Ciudad
FROM Clientes;


-- ============================================================
-- PASO 4: FILTROS Y ORDENAMIENTO
-- ============================================================


-- Mostrar los clientes de Guayaquil.
-- WHERE filtra los registros.

SELECT
    ID_Cliente,
    Nombre_Cliente,
    Ciudad
FROM Clientes
WHERE Ciudad = 'Guayaquil';


-- Buscar el cliente C001 de Guayaquil.
-- AND exige que se cumplan ambas condiciones.

SELECT *
FROM Clientes
WHERE Ciudad = 'Guayaquil'
AND ID_Cliente = 'C001';


-- Mostrar clientes de Guayaquil o Quito.
-- OR permite que se cumpla cualquiera de las condiciones.

SELECT *
FROM Clientes
WHERE Ciudad = 'Guayaquil'
OR Ciudad = 'Quito';


-- Mostrar clientes de tres ciudades.
-- IN permite buscar varios valores.

SELECT *
FROM Clientes
WHERE Ciudad IN ('Guayaquil', 'Quito', 'Cuenca');


-- Mostrar clientes con codigos entre C002 y C004.
-- BETWEEN incluye ambos limites.

SELECT *
FROM Clientes
WHERE ID_Cliente BETWEEN 'C002' AND 'C004';


-- Ordenar los clientes por nombre.
-- ASC ordena de forma ascendente.

SELECT *
FROM Clientes
ORDER BY Nombre_Cliente ASC;


-- Mostrar los primeros tres clientes.
-- LIMIT restringe la cantidad de registros.

SELECT *
FROM Clientes
ORDER BY ID_Cliente ASC
LIMIT 3;


-- ============================================================
-- PASO 5: FUNCIONES DE AGREGACION
-- ============================================================


-- Contar los registros de ventas.
-- COUNT(*) cuenta las filas.

SELECT
    COUNT(*) AS Total_Ventas
FROM Ventas;


-- Revisar el tipo de dato del importe de venta.
-- typeof muestra el tipo de dato almacenado.

SELECT
    ID_Factura,
    Total_Venta,
    typeof(Total_Venta) AS Tipo_Dato
FROM Ventas
LIMIT 5;


-- Calcular las ventas totales.
-- REPLACE elimina el dolar y el punto de miles. CAST convierte a numero y SUM suma los importes.

SELECT
    SUM(
        CAST(
            REPLACE(
                REPLACE(Total_Venta, '$', ''),
                '.', ''
            ) AS REAL
        )
    ) AS Ventas_Totales
FROM Ventas;


-- Calcular los costos totales.
-- Convertir los importes a numeros antes de sumarlos.

SELECT
    SUM(
        CAST(
            REPLACE(
                REPLACE(Costo_Total, '$', ''),
                '.', ''
            ) AS REAL
        )
    ) AS Costos_Totales
FROM Ventas;


-- Calcular la utilidad bruta.
-- Restar los costos totales de las ventas totales.

SELECT
    SUM(CAST(REPLACE(REPLACE(Total_Venta, '$', ''), '.', '') AS REAL))
    -
    SUM(CAST(REPLACE(REPLACE(Costo_Total, '$', ''), '.', '') AS REAL))
    AS Utilidad_Bruta
FROM Ventas;


-- Calcular la venta promedio, maxima y minima.
-- AVG calcula el promedio, MAX el mayor valor y MIN el menor.

SELECT
    ROUND(AVG(CAST(REPLACE(REPLACE(Total_Venta, '$', ''), '.', '') AS REAL)), 2)
        AS Venta_Promedio,

    MAX(CAST(REPLACE(REPLACE(Total_Venta, '$', ''), '.', '') AS REAL))
        AS Venta_Maxima,

    MIN(CAST(REPLACE(REPLACE(Total_Venta, '$', ''), '.', '') AS REAL))
        AS Venta_Minima

FROM Ventas;


-- ============================================================
-- PASO 6: GROUP BY Y HAVING
-- ============================================================


-- Calcular las ventas por cliente.
-- GROUP BY agrupa las ventas por codigo de cliente.

SELECT
    ID_Cliente,
    SUM(
        CAST(
            REPLACE(REPLACE(Total_Venta, '$', ''), '.', '')
            AS REAL
        )
    ) AS Ventas_Totales
FROM Ventas
GROUP BY ID_Cliente
ORDER BY Ventas_Totales DESC;


-- Mostrar clientes con ventas superiores a 1000.
-- HAVING filtra los resultados agrupados.

SELECT
    ID_Cliente,
    SUM(
        CAST(
            REPLACE(REPLACE(Total_Venta, '$', ''), '.', '')
            AS REAL
        )
    ) AS Ventas_Totales
FROM Ventas
GROUP BY ID_Cliente
HAVING Ventas_Totales > 1000
ORDER BY Ventas_Totales DESC;


-- Calcular las ventas por producto.
-- Agrupar por producto y ordenar de mayor a menor.

SELECT
    ID_Producto,
    SUM(
        CAST(
            REPLACE(REPLACE(Total_Venta, '$', ''), '.', '')
            AS REAL
        )
    ) AS Ventas_Totales
FROM Ventas
GROUP BY ID_Producto
ORDER BY Ventas_Totales DESC;


-- ============================================================
-- PASO 7: RELACIONES ENTRE TABLAS
-- ============================================================


-- Relacionar las ventas con los clientes.
-- INNER JOIN muestra las coincidencias entre las tablas.

SELECT
    Ventas.ID_Factura,
    Ventas.ID_Cliente,
    Clientes.Nombre_Cliente
FROM Ventas
INNER JOIN Clientes
    ON Ventas.ID_Cliente = Clientes.ID_Cliente;


-- Mostrar cada factura con el cliente y el producto.
-- INNER JOIN relaciona las tres tablas por sus codigos.

SELECT
    V.ID_Factura,
    C.Nombre_Cliente,
    P.Nombre_Producto,
    V.Total_Venta
FROM Ventas AS V
INNER JOIN Clientes AS C
    ON V.ID_Cliente = C.ID_Cliente
INNER JOIN Productos AS P
    ON V.ID_Producto = P.ID_Producto;


-- Mostrar los clientes y sus facturas.
-- LEFT JOIN conserva los clientes aunque no tengan ventas.

SELECT
    C.ID_Cliente,
    C.Nombre_Cliente,
    V.ID_Factura
FROM Clientes AS C
LEFT JOIN Ventas AS V
    ON C.ID_Cliente = V.ID_Cliente
ORDER BY C.ID_Cliente;


-- ============================================================
-- PASO 8: ANALISIS FINANCIERO Y CARTERA
-- ============================================================


-- Revisar los registros de pagos.

SELECT *
FROM Pagos;


-- Revisar las columnas de la tabla Pagos.
-- PRAGMA table_info muestra la estructura de la tabla.

PRAGMA table_info(Pagos);


-- Calcular el total de pagos recibidos.
-- Convertir los importes a numeros y sumarlos.

SELECT
    SUM(
        CAST(
            REPLACE(
                REPLACE(Valor_Pagado, '$', ''),
                '.', ''
            ) AS REAL
        )
    ) AS Total_Pagos_Recibidos
FROM Pagos;


-- Calcular la cartera pendiente total.
-- Restar los pagos recibidos de las ventas totales.

SELECT
    (
        SELECT SUM(
            CAST(REPLACE(REPLACE(Total_Venta, '$', ''), '.', '') AS REAL)
        )
        FROM Ventas
    )
    -
    (
        SELECT SUM(
            CAST(REPLACE(REPLACE(Valor_Pagado, '$', ''), '.', '') AS REAL)
        )
        FROM Pagos
    ) AS Cartera_Pendiente;


-- Calcular ventas, pagos y saldo por factura y cliente.
-- LEFT JOIN conserva las facturas sin pagos. COALESCE reemplaza los valores nulos por cero.

SELECT
    V.ID_Factura,
    V.ID_Cliente,

    CAST(REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '') AS REAL)
        AS Total_Venta,

    COALESCE(
        SUM(CAST(REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '') AS REAL)),
        0
    ) AS Pagos_Recibidos,

    CAST(REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '') AS REAL)
    -
    COALESCE(
        SUM(CAST(REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '') AS REAL)),
        0
    ) AS Saldo_Pendiente

FROM Ventas AS V
LEFT JOIN Pagos AS P
    ON V.ID_Factura = P.ID_Factura
GROUP BY V.ID_Factura, V.ID_Cliente, V.Total_Venta
ORDER BY V.ID_Factura;


-- Revisar el formato de las fechas de vencimiento.

SELECT
    ID_Factura,
    Fecha_Vencimiento
FROM Ventas
LIMIT 5;


-- Convertir las fechas al formato AAAA-MM-DD.
-- substr e instr extraen las partes de la fecha y printf las ordena.

SELECT
        ID_Factura,
        Fecha_Vencimiento,

        printf('%04d-%02d-%02d',
            CAST(substr(Fecha_Vencimiento,
                instr(Fecha_Vencimiento, '/') +
                instr(substr(Fecha_Vencimiento,
                    instr(Fecha_Vencimiento, '/') + 1), '/') + 1
            ) AS INTEGER),

            CAST(substr(Fecha_Vencimiento,
                instr(Fecha_Vencimiento, '/') + 1
            ) AS INTEGER),

            CAST(Fecha_Vencimiento AS INTEGER)
        ) AS Fecha_Convertida

    FROM Ventas
LIMIT 5;


-- Comprobar los dias desde el vencimiento de F001.
-- julianday permite restar las fechas.

SELECT
    'F001' AS ID_Factura,
    CAST(
        julianday('2026-11-23') -
        julianday('2026-02-04')
    AS INTEGER) AS Dias_Atraso;


-- Calcular los dias desde el vencimiento.
-- MAX evita mostrar valores negativos. No se consideran los pagos.

SELECT
    ID_Factura,
    Fecha_Vencimiento,

    MAX(
        0,
        CAST(
            julianday('2026-11-23') -
            julianday(
                printf('%04d-%02d-%02d',
                    CAST(
                        substr(
                            Fecha_Vencimiento,
                            instr(Fecha_Vencimiento, '/') +
                            instr(
                                substr(
                                    Fecha_Vencimiento,
                                    instr(Fecha_Vencimiento, '/') + 1
                                ),
                                '/'
                            ) + 1
                        ) AS INTEGER
                    ),
                    CAST(
                        substr(
                            Fecha_Vencimiento,
                            instr(Fecha_Vencimiento, '/') + 1
                        ) AS INTEGER
                    ),
                    CAST(Fecha_Vencimiento AS INTEGER)
                )
            )
        AS INTEGER)
    ) AS Dias_Atraso

FROM Ventas
LIMIT 5;


-- Practicar la clasificacion por dias desde el vencimiento.
-- WITH separa el calculo en etapas. CASE clasifica los dias.
-- Este ejercicio no considera pagos ni saldos pendientes.

WITH Fechas AS (
    -- Primera etapa: Convertir las fechas al formato AAAA-MM-DD.
    SELECT
        ID_Factura,
        Fecha_Vencimiento,
        printf('%04d-%02d-%02d',
            CAST(substr(Fecha_Vencimiento,
                instr(Fecha_Vencimiento, '/') +
                instr(substr(Fecha_Vencimiento,
                    instr(Fecha_Vencimiento, '/') + 1), '/') + 1
            ) AS INTEGER),
            CAST(substr(Fecha_Vencimiento,
                instr(Fecha_Vencimiento, '/') + 1
            ) AS INTEGER),
            CAST(Fecha_Vencimiento AS INTEGER)
        ) AS Fecha_Convertida
    FROM Ventas
),

Atrasos AS (
    -- Segunda etapa: Calcular los días de atraso.
    SELECT
        ID_Factura,
        Fecha_Vencimiento,
        MAX(0, CAST(
            julianday('2026-11-23') -
            julianday(Fecha_Convertida)
        AS INTEGER)) AS Dias_Atraso
    FROM Fechas
)

-- Tercera etapa: Clasificar cada factura.
SELECT
    ID_Factura,
    Fecha_Vencimiento,
    Dias_Atraso,

    CASE
        WHEN Dias_Atraso = 0 THEN 'Al día'
        WHEN Dias_Atraso BETWEEN 1 AND 30
            THEN 'Vencida 1-30 días'
        WHEN Dias_Atraso BETWEEN 31 AND 60
            THEN 'Vencida 31-60 días'
        ELSE 'Vencida +60 días'
    END AS Clasificacion_Por_Fecha

FROM Atrasos
ORDER BY ID_Factura;


-- Calcular el saldo pendiente de cada factura.
-- Restar los pagos de cada venta. COALESCE reemplaza los pagos nulos por cero.

SELECT
    V.ID_Factura,
    CAST(REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '') AS REAL) AS Total_Venta,
    COALESCE(SUM(CAST(REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '') AS REAL)), 0) AS Pagos_Recibidos,
    CAST(REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '') AS REAL)
    - COALESCE(SUM(CAST(REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '') AS REAL)), 0) AS Saldo_Pendiente
FROM Ventas AS V
LEFT JOIN Pagos AS P
    ON V.ID_Factura = P.ID_Factura
GROUP BY V.ID_Factura, V.Total_Venta
ORDER BY V.ID_Factura;


-- Mostrar solamente las facturas con saldo pendiente.
-- La subconsulta calcula los saldos y WHERE selecciona los mayores a cero.

SELECT
    ID_Factura,
    Total_Venta,
    Pagos_Recibidos,
    Saldo_Pendiente
FROM (
    SELECT
        V.ID_Factura,
        CAST(REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '') AS REAL) AS Total_Venta,
        COALESCE(SUM(CAST(REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '') AS REAL)), 0) AS Pagos_Recibidos,
        CAST(REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '') AS REAL)
        - COALESCE(SUM(CAST(REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '') AS REAL)), 0) AS Saldo_Pendiente
    FROM Ventas AS V
    LEFT JOIN Pagos AS P
        ON V.ID_Factura = P.ID_Factura
    GROUP BY V.ID_Factura, V.Total_Venta
) AS Cartera
WHERE Saldo_Pendiente > 0
ORDER BY ID_Factura;


-- Clasificar las facturas pendientes por dias de atraso.
-- Calcular los dias desde el vencimiento y el saldo. CASE asigna el rango de atraso.

SELECT
    ID_Factura,
    Fecha_Vencimiento,
    Dias_Atraso,
    Saldo_Pendiente,

    CASE
        WHEN Dias_Atraso = 0 THEN 'Al dia'
        WHEN Dias_Atraso BETWEEN 1 AND 30
            THEN 'Vencida 1-30 dias'
        WHEN Dias_Atraso BETWEEN 31 AND 60
            THEN 'Vencida 31-60 dias'
        ELSE 'Vencida +60 dias'
    END AS Clasificacion_Cartera

FROM (
    SELECT
        V.ID_Factura,
        V.Fecha_Vencimiento,

        MAX(0, CAST(
            julianday('2026-11-23') -
            julianday(
                printf('%04d-%02d-%02d',
                    CAST(substr(
                        V.Fecha_Vencimiento,
                        instr(V.Fecha_Vencimiento, '/') +
                        instr(substr(
                            V.Fecha_Vencimiento,
                            instr(V.Fecha_Vencimiento, '/') + 1
                        ), '/') + 1
                    ) AS INTEGER),

                    CAST(substr(
                        V.Fecha_Vencimiento,
                        instr(V.Fecha_Vencimiento, '/') + 1
                    ) AS INTEGER),

                    CAST(V.Fecha_Vencimiento AS INTEGER)
                )
            )
        AS INTEGER)) AS Dias_Atraso,

        CAST(
            REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '')
            AS REAL
        )
        -
        COALESCE(
            SUM(CAST(
                REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '')
                AS REAL
            )), 0
        ) AS Saldo_Pendiente

    FROM Ventas AS V

    LEFT JOIN Pagos AS P
        ON V.ID_Factura = P.ID_Factura

    GROUP BY
        V.ID_Factura,
        V.Fecha_Vencimiento,
        V.Total_Venta

) AS Cartera

WHERE Saldo_Pendiente > 0

ORDER BY Dias_Atraso DESC;


-- Contar las facturas pendientes y sumar sus saldos.
-- No se filtra por fecha de vencimiento.

SELECT
    COUNT(*) AS Facturas_Pendientes,
    SUM(Saldo_Pendiente) AS Total_Cartera_Pendiente
FROM (
    SELECT
        V.ID_Factura,
        CAST(
            REPLACE(REPLACE(V.Total_Venta, '$', ''), '.', '')
            AS REAL
        )
        -
        COALESCE(
            SUM(
                CAST(
                    REPLACE(REPLACE(P.Valor_Pagado, '$', ''), '.', '')
                    AS REAL
                )
            ), 0
        ) AS Saldo_Pendiente

    FROM Ventas AS V
    LEFT JOIN Pagos AS P
        ON V.ID_Factura = P.ID_Factura

    GROUP BY
        V.ID_Factura,
        V.Total_Venta
) AS Cartera

WHERE Saldo_Pendiente > 0;


-- ============================================================
-- PASO 9: MINI PROYECTO FINANCIERO
-- ============================================================


-- Actividad 45: Calcular los principales indicadores financieros.
-- Las subconsultas suman las ventas, costos y pagos. Luego se calcula la utilidad y la cartera pendiente.

SELECT
    Ventas_Totales,
    Costos_Totales,
    Ventas_Totales - Costos_Totales AS Utilidad_Bruta,
    Pagos_Recibidos,
    Ventas_Totales - Pagos_Recibidos AS Cartera_Pendiente
FROM (
    SELECT
        (SELECT SUM(CAST(REPLACE(REPLACE(
            Total_Venta, '$', ''), '.', '') AS REAL))
         FROM Ventas) AS Ventas_Totales,

        (SELECT SUM(CAST(REPLACE(REPLACE(
            Costo_Total, '$', ''), '.', '') AS REAL))
         FROM Ventas) AS Costos_Totales,

        (SELECT SUM(CAST(REPLACE(REPLACE(
            Valor_Pagado, '$', ''), '.', '') AS REAL))
         FROM Pagos) AS Pagos_Recibidos
) AS Resumen_Financiero;


-- Actividad 46: Calcular el margen bruto.
-- Dividir la utilidad bruta entre las ventas y multiplicar por 100. NULLIF evita dividir entre cero.

SELECT
    Ventas_Totales,
    Costos_Totales,
    Ventas_Totales - Costos_Totales AS Utilidad_Bruta,
    ROUND(
        (Ventas_Totales - Costos_Totales)
        * 100.0 / NULLIF(Ventas_Totales, 0),
        2
    ) AS Margen_Bruto_Porcentaje
FROM (
    SELECT
        SUM(CAST(REPLACE(REPLACE(
            Total_Venta, '$', ''), '.', '') AS REAL))
            AS Ventas_Totales,
        SUM(CAST(REPLACE(REPLACE(
            Costo_Total, '$', ''), '.', '') AS REAL))
            AS Costos_Totales
    FROM Ventas
) AS Rentabilidad;


-- Actividad 46: Revisar la tabla Productos.
-- LIMIT muestra los primeros cinco registros.

SELECT *
FROM Productos
LIMIT 5;


-- Actividad 46: Calcular la rentabilidad por producto.
-- Agrupar las ventas y costos por producto. Calcular la utilidad y el margen bruto.

SELECT
    ID_Producto,
    Nombre_Producto,
    Ventas_Totales,
    Costos_Totales,
    Ventas_Totales - Costos_Totales AS Utilidad_Bruta,
    ROUND(
        (Ventas_Totales - Costos_Totales)
        * 100.0 / NULLIF(Ventas_Totales, 0),
        2
    ) AS Margen_Bruto_Porcentaje
FROM (
    SELECT
        P.ID_Producto,
        P.Nombre_Producto,
        SUM(CAST(REPLACE(REPLACE(
            V.Total_Venta, '$', ''), '.', '') AS REAL))
            AS Ventas_Totales,
        SUM(CAST(REPLACE(REPLACE(
            V.Costo_Total, '$', ''), '.', '') AS REAL))
            AS Costos_Totales
    FROM Ventas AS V
    INNER JOIN Productos AS P
        ON V.ID_Producto = P.ID_Producto
    GROUP BY P.ID_Producto, P.Nombre_Producto
) AS Rentabilidad
ORDER BY Utilidad_Bruta DESC;


-- Actividad 47: Calcular la cartera por cliente.
-- Calcular primero el saldo por factura y luego sumar por cliente.

SELECT
    ID_Cliente,
    SUM(Total_Venta) AS Ventas_Totales,
    SUM(Pagos_Recibidos) AS Pagos_Totales,
    SUM(Total_Venta - Pagos_Recibidos) AS Saldo_Pendiente
FROM (
    SELECT
        V.ID_Cliente,
        V.ID_Factura,
        CAST(REPLACE(REPLACE(
            V.Total_Venta, '$', ''), '.', '') AS REAL)
            AS Total_Venta,
        COALESCE(SUM(CAST(REPLACE(REPLACE(
            P.Valor_Pagado, '$', ''), '.', '') AS REAL)), 0)
            AS Pagos_Recibidos
    FROM Ventas AS V
    LEFT JOIN Pagos AS P
        ON V.ID_Factura = P.ID_Factura
    GROUP BY V.ID_Cliente, V.ID_Factura, V.Total_Venta
) AS Cartera
GROUP BY ID_Cliente
ORDER BY Saldo_Pendiente DESC;


-- Actividad 47: Calcular el porcentaje de ventas cobradas por cliente.
-- Dividir los pagos entre las ventas y multiplicar por 100. ROUND redondea a dos decimales.

SELECT
    ID_Cliente,
    SUM(Total_Venta) AS Ventas_Totales,
    SUM(Pagos_Recibidos) AS Pagos_Totales,
    SUM(Total_Venta - Pagos_Recibidos) AS Saldo_Pendiente,
    ROUND(
        SUM(Pagos_Recibidos) * 100.0 /
        NULLIF(SUM(Total_Venta), 0),
        2
    ) AS Porcentaje_Recuperacion
FROM (
    SELECT
        V.ID_Cliente,
        V.ID_Factura,
        CAST(REPLACE(REPLACE(
            V.Total_Venta, '$', ''), '.', '') AS REAL)
            AS Total_Venta,
        COALESCE(SUM(CAST(REPLACE(REPLACE(
            P.Valor_Pagado, '$', ''), '.', '') AS REAL)), 0)
            AS Pagos_Recibidos
    FROM Ventas AS V
    LEFT JOIN Pagos AS P
        ON V.ID_Factura = P.ID_Factura
    GROUP BY V.ID_Cliente, V.ID_Factura, V.Total_Venta
) AS Cartera
GROUP BY ID_Cliente
ORDER BY Porcentaje_Recuperacion ASC;


-- Actividad 47: Clasificar la prioridad de cobranza por cliente.
-- CASE asigna la prioridad segun el saldo pendiente.

SELECT
    ID_Cliente,
    Saldo_Pendiente,
    CASE
        WHEN Saldo_Pendiente = 0 THEN 'Sin deuda'
        WHEN Saldo_Pendiente >= 1000 THEN 'Alta'
        WHEN Saldo_Pendiente >= 500 THEN 'Media'
        ELSE 'Baja'
    END AS Prioridad_Cobranza
FROM (
    SELECT
        ID_Cliente,
        SUM(Total_Venta - Pagos_Recibidos)
            AS Saldo_Pendiente
    FROM (
        SELECT
            V.ID_Cliente,
            V.ID_Factura,
            CAST(REPLACE(REPLACE(
                V.Total_Venta, '$', ''), '.', '') AS REAL)
                AS Total_Venta,
            COALESCE(SUM(CAST(REPLACE(REPLACE(
                P.Valor_Pagado, '$', ''), '.', '') AS REAL)), 0)
                AS Pagos_Recibidos
        FROM Ventas AS V
        LEFT JOIN Pagos AS P
            ON V.ID_Factura = P.ID_Factura
        GROUP BY V.ID_Cliente, V.ID_Factura, V.Total_Venta
    ) AS Facturas
    GROUP BY ID_Cliente
) AS Cartera
ORDER BY Saldo_Pendiente DESC;
