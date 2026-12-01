# ==================================================
# PROYECTO INTEGRADOR DE DATA ANALYTICS
# Empresa: Comercial Andina S.A.
# Autora: Andrea Natali Zurita Núñez
# Clase 4: Python para Análisis de Datos
# Fecha de elaboración: 26/11/2026
# Fecha de corte financiero: 23/11/2026
# ==================================================

# Objetivo:
# Analizar las ventas, costos, rentabilidad, pagos
# y cuentas por cobrar de Comercial Andina S.A.
# utilizando Python.


# PASO 1. PREPARACIÓN DEL ENTORNO DE TRABAJO

# Importar Pandas para trabajar y analizar los datos.
import pandas as pd

# Importar Matplotlib para crear gráficos.
import matplotlib.pyplot as plt

# Importar Seaborn para mejorar la presentación de los gráficos.
import seaborn as sns

# Importar SQLite3 para conectarnos con la base de datos SQL.
import sqlite3

# Importar Openpyxl para trabajar con archivos de Excel.
import openpyxl

# Importar Path para manejar las rutas de archivos y carpetas.
from pathlib import Path

# Definir la fecha de corte que utilizaremos en el análisis.
# Usamos la misma fecha de Excel y SQL para comparar los resultados.
fecha_corte = pd.Timestamp("2026-11-23")

# Mostrar un mensaje de inicio del proyecto.
print("PROYECTO INTEGRADOR DE DATA ANALYTICS")
print("Comercial Andina S.A.")
print("Análisis financiero con Python")
print("Fecha de corte:", fecha_corte.strftime("%d/%m/%Y"))
print("Librerías importadas correctamente.")

# ==================================================
# PASO 2. IMPORTACIÓN Y EXPLORACIÓN DE DATOS
# ==================================================

# PRIMERA ACTIVIDAD: CONFIGURACIÓN DE RUTAS
# E IMPORTACIÓN DE ARCHIVOS CSV.

# Identificar la carpeta donde está guardado el archivo Python.
ruta_python = Path(__file__).resolve().parent

# Identificar la carpeta principal del proyecto integrador.
ruta_proyecto = ruta_python.parent

# Definir la ubicación de las carpetas de trabajo.
ruta_excel = ruta_proyecto / "01_Datos_Excel"
ruta_sql = ruta_proyecto / "02_SQL"
ruta_graficos = ruta_python / "Graficos"
ruta_resultados = ruta_python / "Resultados"

# Importar los cuatro archivos CSV utilizando Pandas.
# Cada archivo se guardará en un DataFrame diferente.
clientes = pd.read_csv(ruta_sql / "Clientes.csv", sep=None, engine="python")
productos = pd.read_csv(ruta_sql / "Productos.csv", sep=None, engine="python")
ventas = pd.read_csv(ruta_sql / "Ventas.csv", sep=None, engine="python")
pagos = pd.read_csv(ruta_sql / "Pagos.csv", sep=None, engine="python")

# Mostrar un mensaje para confirmar la importación.
print("\nPASO 2. IMPORTACIÓN Y EXPLORACIÓN DE DATOS")
print("Archivos CSV importados correctamente.")

# Mostrar la cantidad de registros de cada tabla.
print("Clientes:", len(clientes))
print("Productos:", len(productos))
print("Ventas:", len(ventas))
print("Pagos:", len(pagos))

# SEGUNDA ACTIVIDAD: EXPLORACIÓN DE LOS DATAFRAMES.

# Agrupar las cuatro tablas para revisarlas con un solo bloque
# de código y evitar repetir las mismas instrucciones.
tablas = {
    "Clientes": clientes,
    "Productos": productos,
    "Ventas": ventas,
    "Pagos": pagos
}

# Recorrer cada tabla utilizando un ciclo for.
for nombre, tabla in tablas.items():

    # Mostrar el nombre de la tabla.
    print("\nTABLA:", nombre)

    # Mostrar los primeros tres registros.
    print(tabla.head(3))

    # Mostrar la cantidad de filas y columnas.
    print("Dimensiones:", tabla.shape)

    # Mostrar los nombres y tipos de datos de las columnas.
    print(tabla.dtypes)

    # TERCERA ACTIVIDAD: LECTURA DE INFORMACIÓN DESDE EXCEL.

# Definir la ubicación del archivo Excel del proyecto.
archivo_excel = ruta_excel / "Base_Datos_Comercial_Andina.xlsx"

# Leer la hoja que contiene los indicadores financieros.
resumen_excel = pd.read_excel(
    archivo_excel, sheet_name="Resumen_Financiero"
)

# Mostrar los indicadores que calculamos anteriormente en Excel.
print("\nRESUMEN FINANCIERO DE EXCEL")
print(resumen_excel)


# CUARTA ACTIVIDAD: CONEXIÓN CON LA BASE DE DATOS SQLITE.

# Definir la ubicación de nuestra base de datos.
archivo_sql = ruta_sql / "Comercial_Andina.db"

# Abrir la base de datos en modo lectura para evitar modificaciones.
conexion = sqlite3.connect(
    archivo_sql.as_uri() + "?mode=ro", uri=True
)

# Consultar los nombres de las tablas de la base de datos.
tablas_sql = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type = 'table';",
    conexion
)

# Mostrar las tablas disponibles en SQLite.
print("\nTABLAS DE LA BASE DE DATOS SQL")
print(tablas_sql)

# Cerrar la conexión después de consultar la información.
conexion.close()

# ==================================================
# PASO 3. LIMPIEZA Y PREPARACIÓN DE DATOS
# ==================================================

# PRIMERA ACTIVIDAD: LIMPIEZA DE COLUMNAS,
# VALORES NULOS Y DUPLICADOS.

print("\nPASO 3. LIMPIEZA Y PREPARACIÓN DE DATOS")

# Recorrer las cuatro tablas para realizar la limpieza.
for nombre, tabla in tablas.items():

    # Eliminar espacios innecesarios en los nombres de las columnas.
    tabla.columns = tabla.columns.str.strip()

    # Eliminar las columnas que están completamente vacías.
    tabla.dropna(axis=1, how="all", inplace=True)

    # Contar los registros duplicados antes de eliminarlos.
    duplicados = tabla.duplicated().sum()

    # Eliminar los registros completamente duplicados.
    tabla.drop_duplicates(inplace=True)

    # Mostrar los resultados de la limpieza.
    print("\nTABLA:", nombre)
    print("Dimensiones:", tabla.shape)
    print("Duplicados eliminados:", duplicados)

    # Mostrar las columnas que quedaron después de la limpieza.
    print("Columnas:", tabla.columns.tolist())

    # Identificar las columnas que todavía contienen valores nulos.
    nulos = tabla.isnull().sum()
    print("Valores nulos:")
    print(nulos[nulos > 0])

    # Eliminar caracteres invisibles de los nombres de las columnas.
# Estos caracteres pueden aparecer al importar archivos CSV.
for nombre, tabla in tablas.items():
    tabla.columns = tabla.columns.str.replace(
        "\ufeff", "", regex=False
    ).str.strip()

# Eliminar la columna del indicador general de pagos.
# Calcularemos este indicador directamente con Python.
pagos.drop(columns=["KPI_Total_Pagos"], inplace=True)

# Mostrar las columnas de Ventas y Pagos después de la limpieza.
print("\nCOLUMNAS DESPUÉS DE LA LIMPIEZA")
print("Ventas:", ventas.columns.tolist())
print("Pagos:", pagos.columns.tolist())

# SEGUNDA ACTIVIDAD: CONVERSIÓN DE VALORES MONETARIOS Y FECHAS.

# Seleccionar únicamente las columnas necesarias de Ventas.
# Los indicadores financieros los calcularemos con Python.
columnas_ventas = [
    "ID_Factura",
    "Fecha_Venta",
    "Fecha_Vencimiento",
    "ID_Cliente",
    "ID_Producto",
    "Cantidad",
    "Precio_Unitario",
    "Total_Venta",
    "Costo_Unitario",
    "Costo_Total"
]

ventas = ventas[columnas_ventas].copy()

# Crear una función para convertir los valores monetarios
# de texto a números, eliminando el símbolo de dólar
# y el punto utilizado como separador de miles.
def convertir_moneda(columna):
    return pd.to_numeric(
        columna.astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(".", "", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip(),
        errors="raise"
    )

# Convertir las columnas monetarias de Ventas.
columnas_monetarias = [
    "Precio_Unitario",
    "Total_Venta",
    "Costo_Unitario",
    "Costo_Total"
]

for columna in columnas_monetarias:
    ventas[columna] = convertir_moneda(ventas[columna])

# Convertir los valores de los pagos a números.
pagos["Valor_Pagado"] = convertir_moneda(pagos["Valor_Pagado"])

# Convertir la cantidad de productos vendidos a números.
ventas["Cantidad"] = pd.to_numeric(ventas["Cantidad"])

# Convertir las fechas de Ventas y Pagos.
# dayfirst=True indica que el día aparece antes del mes.
ventas["Fecha_Venta"] = pd.to_datetime(
    ventas["Fecha_Venta"], dayfirst=True
)

ventas["Fecha_Vencimiento"] = pd.to_datetime(
    ventas["Fecha_Vencimiento"], dayfirst=True
)

pagos["Fecha_Pago"] = pd.to_datetime(
    pagos["Fecha_Pago"], dayfirst=True
)


# TERCERA ACTIVIDAD: VALIDACIÓN DE LOS DATOS LIMPIOS.

# Verificar que no existan valores nulos en Ventas y Pagos.
print("\nVALIDACIÓN DE DATOS LIMPIOS")
print("Valores nulos en Ventas:", ventas.isnull().sum().sum())
print("Valores nulos en Pagos:", pagos.isnull().sum().sum())

# Verificar la cantidad de registros después de la limpieza.
print("Registros de Ventas:", len(ventas))
print("Registros de Pagos:", len(pagos))

# Verificar los valores monetarios convertidos.
print("Total ventas:", ventas["Total_Venta"].sum())
print("Total costos:", ventas["Costo_Total"].sum())
print("Total pagos:", pagos["Valor_Pagado"].sum())

# ==================================================
# PASO 4. MANIPULACIÓN Y RELACIÓN DE DATOS
# ==================================================

# PRIMERA ACTIVIDAD: AGRUPACIÓN DE PAGOS POR FACTURA.

# Sumar los pagos recibidos por cada factura.
# Una factura puede tener uno o varios pagos.
pagos_factura = pagos.groupby(
    "ID_Factura", as_index=False
)["Valor_Pagado"].sum()

# Cambiar el nombre de la columna para facilitar su identificación.
pagos_factura = pagos_factura.rename(
    columns={"Valor_Pagado": "Pagos_Recibidos"}
)


# SEGUNDA ACTIVIDAD: RELACIÓN DE LAS TABLAS.

# Relacionar las ventas con los datos de los clientes.
# how="left" permite conservar todas las facturas de Ventas.
analisis = ventas.merge(
    clientes[["ID_Cliente", "Nombre_Cliente", "Ciudad"]],
    on="ID_Cliente",
    how="left",
    validate="many_to_one"
)

# Relacionar las ventas con los nombres de los productos.
analisis = analisis.merge(
    productos[["ID_Producto", "Nombre_Producto"]],
    on="ID_Producto",
    how="left",
    validate="many_to_one"
)

# Relacionar las facturas con los pagos recibidos.
analisis = analisis.merge(
    pagos_factura,
    on="ID_Factura",
    how="left",
    validate="one_to_one"
)

# Asignar cero a las facturas que no tienen pagos registrados.
analisis["Pagos_Recibidos"] = analisis["Pagos_Recibidos"].fillna(0)


# TERCERA ACTIVIDAD: CREACIÓN DE COLUMNAS FINANCIERAS.

# Calcular la utilidad bruta de cada factura.
analisis["Utilidad_Bruta"] = (
    analisis["Total_Venta"] - analisis["Costo_Total"]
)

# Calcular el saldo pendiente de cada factura.
analisis["Saldo_Pendiente"] = (
    analisis["Total_Venta"] - analisis["Pagos_Recibidos"]
)

# Verificar los resultados después de relacionar las tablas.
print("\nPASO 4. MANIPULACIÓN Y RELACIÓN DE DATOS")
print("Total de facturas:", len(analisis))
print("Clientes sin identificar:", analisis["Nombre_Cliente"].isnull().sum())
print("Productos sin identificar:", analisis["Nombre_Producto"].isnull().sum())
print("Utilidad bruta total:", analisis["Utilidad_Bruta"].sum())
print("Total pagos recibidos:", analisis["Pagos_Recibidos"].sum())
print("Total cuentas por cobrar:", analisis["Saldo_Pendiente"].sum())

# ==================================================
# PASO 5. ANÁLISIS DE INDICADORES FINANCIEROS
# ==================================================

# PRIMERA ACTIVIDAD: CÁLCULO DE INDICADORES FINANCIEROS.

# Calcular las ventas, costos y utilidad bruta total.
ventas_totales = analisis["Total_Venta"].sum()
costos_totales = analisis["Costo_Total"].sum()
utilidad_bruta = analisis["Utilidad_Bruta"].sum()

# Calcular el porcentaje de utilidad sobre las ventas.
margen_bruto = utilidad_bruta / ventas_totales * 100

# Calcular los pagos recibidos y las cuentas por cobrar.
pagos_totales = analisis["Pagos_Recibidos"].sum()
cuentas_por_cobrar = analisis["Saldo_Pendiente"].sum()

# Calcular el porcentaje de cartera pendiente y cobrada.
porcentaje_pendiente = cuentas_por_cobrar / ventas_totales * 100
porcentaje_cobrado = pagos_totales / ventas_totales * 100

# Contar las facturas pagadas y pendientes.
facturas_pagadas = (analisis["Saldo_Pendiente"] == 0).sum()
facturas_pendientes = (analisis["Saldo_Pendiente"] > 0).sum()

# Calcular el porcentaje de facturas pendientes.
porcentaje_facturas_pendientes = (
    facturas_pendientes / len(analisis) * 100
)


# SEGUNDA ACTIVIDAD: CREACIÓN DEL RESUMEN FINANCIERO.

# Crear un DataFrame para organizar los indicadores calculados.
# Esta tabla nos permitirá presentar y exportar los resultados.
resumen_financiero = pd.DataFrame({
    "Indicador": [
        "Ventas totales",
        "Costos totales",
        "Utilidad bruta",
        "Margen bruto (%)",
        "Pagos recibidos",
        "Cuentas por cobrar",
        "Cartera pendiente (%)",
        "Cartera cobrada (%)",
        "Facturas pagadas",
        "Facturas pendientes",
        "Facturas pendientes (%)"
    ],
    "Resultado": [
        ventas_totales,
        costos_totales,
        utilidad_bruta,
        margen_bruto,
        pagos_totales,
        cuentas_por_cobrar,
        porcentaje_pendiente,
        porcentaje_cobrado,
        facturas_pagadas,
        facturas_pendientes,
        porcentaje_facturas_pendientes
    ]
})

# Redondear los resultados a dos decimales.
resumen_financiero["Resultado"] = (
    resumen_financiero["Resultado"].round(2)
)


# TERCERA ACTIVIDAD: PRESENTACIÓN Y VALIDACIÓN DE RESULTADOS.

# Mostrar el resumen financiero sin los índices de las filas.
print("\nPASO 5. ANÁLISIS DE INDICADORES FINANCIEROS")
print(resumen_financiero.to_string(index=False))

# Comprobar que las ventas sean iguales a los pagos
# recibidos más las cuentas por cobrar.
diferencia = ventas_totales - pagos_totales - cuentas_por_cobrar

print("\nVALIDACIÓN FINANCIERA")
print("Diferencia de conciliación:", round(diferencia, 2))

# PASO 6. ANÁLISIS DE VENTAS Y RENTABILIDAD
# ==================================================

# PRIMERA ACTIVIDAD: ANÁLISIS DE VENTAS POR CLIENTE.

# Agrupar las ventas por nombre del cliente
# y sumar el valor total de sus compras.
ventas_cliente = analisis.groupby(
    "Nombre_Cliente"
)["Total_Venta"].sum()

# Ordenar las ventas de mayor a menor.
ventas_cliente = ventas_cliente.sort_values(ascending=False)

# Mostrar los resultados de las ventas por cliente.
print("\nPASO 6. ANÁLISIS DE VENTAS Y RENTABILIDAD")
print("\nVENTAS POR CLIENTE")
print(ventas_cliente)

# SEGUNDA ACTIVIDAD: ANÁLISIS DE VENTAS Y RENTABILIDAD POR PRODUCTO.

# Agrupar las ventas, costos y utilidad bruta por producto.
# Sumar los valores correspondientes a cada producto.
rentabilidad_producto = analisis.groupby("Nombre_Producto")[
    ["Total_Venta", "Costo_Total", "Utilidad_Bruta"]
].sum()

# Calcular el porcentaje de rentabilidad de cada producto.
rentabilidad_producto["Margen_Bruto"] = (
    rentabilidad_producto["Utilidad_Bruta"] /
    rentabilidad_producto["Total_Venta"] * 100
)

# Redondear el porcentaje a dos decimales.
rentabilidad_producto["Margen_Bruto"] = (
    rentabilidad_producto["Margen_Bruto"].round(2)
)

# Ordenar los productos según sus ventas de mayor a menor.
rentabilidad_producto = rentabilidad_producto.sort_values(
    "Total_Venta", ascending=False
)

# Mostrar los resultados.
print("\nVENTAS Y RENTABILIDAD POR PRODUCTO")
print(rentabilidad_producto.to_string())

# TERCERA ACTIVIDAD: ANÁLISIS DE VENTAS POR CIUDAD.

# Agrupar las ventas por ciudad y sumar sus valores.
ventas_ciudad = analisis.groupby("Ciudad")["Total_Venta"].sum()

# Ordenar las ventas de mayor a menor.
ventas_ciudad = ventas_ciudad.sort_values(ascending=False)

# Mostrar las ventas por ciudad.
print("\nVENTAS POR CIUDAD")
print(ventas_ciudad)


# CUARTA ACTIVIDAD: ANÁLISIS DE VENTAS POR MES.

# Crear una columna con el número del mes de cada venta.
analisis["Mes"] = analisis["Fecha_Venta"].dt.month

# Agrupar las ventas por mes y sumar sus valores.
ventas_mes = analisis.groupby("Mes")["Total_Venta"].sum()

# Mostrar las ventas mensuales.
print("\nVENTAS POR MES")
print(ventas_mes)

# ==================================================
# PASO 7. ANÁLISIS DE CUENTAS POR COBRAR
# ==================================================

# PRIMERA ACTIVIDAD: IDENTIFICACIÓN DEL ESTADO DE LAS FACTURAS.

# Crear una columna para indicar el estado de cada factura.
# Inicialmente asignamos el estado Pagada a todas las facturas.
analisis["Estado_Pago"] = "Pagada"

# Cambiar el estado a Pendiente cuando el saldo sea mayor a cero.
analisis.loc[
    analisis["Saldo_Pendiente"] > 0, "Estado_Pago"
] = "Pendiente"

# Mostrar la factura, el saldo pendiente y su estado.
print("\nPASO 7. ANÁLISIS DE CUENTAS POR COBRAR")
print("\nESTADO DE LAS FACTURAS")

print(analisis[
    ["ID_Factura", "Saldo_Pendiente", "Estado_Pago"]
].to_string(index=False))

# SEGUNDA ACTIVIDAD: DÍAS DE ATRASO Y ANTIGÜEDAD DE CARTERA.

# Calcular los días transcurridos desde el vencimiento
# de cada factura hasta nuestra fecha de corte.
analisis["Dias_Atraso"] = (
    fecha_corte - analisis["Fecha_Vencimiento"]
).dt.days

# Asignar cero días de atraso a las facturas pagadas.
analisis.loc[
    analisis["Estado_Pago"] == "Pagada", "Dias_Atraso"
] = 0

# Asignar cero cuando la factura todavía no ha vencido.
analisis.loc[
    analisis["Dias_Atraso"] < 0, "Dias_Atraso"
] = 0

# Crear una columna para clasificar la antigüedad de cartera.
analisis["Antiguedad_Cartera"] = "Vigente"

# Clasificar las facturas con atraso de 1 a 30 días.
analisis.loc[
    analisis["Dias_Atraso"] > 0, "Antiguedad_Cartera"
] = "1 a 30 dias"

# Clasificar las facturas con atraso de 31 a 60 días.
analisis.loc[
    analisis["Dias_Atraso"] > 30, "Antiguedad_Cartera"
] = "31 a 60 dias"

# Clasificar las facturas con atraso superior a 60 días.
analisis.loc[
    analisis["Dias_Atraso"] > 60, "Antiguedad_Cartera"
] = "Mas de 60 dias"

# Identificar las facturas que ya están pagadas.
analisis.loc[
    analisis["Estado_Pago"] == "Pagada", "Antiguedad_Cartera"
] = "Pagada"

# Mostrar los resultados de la antigüedad de cartera.
print("\nANTIGÜEDAD DE CARTERA")

print(analisis[
    ["ID_Factura", "Saldo_Pendiente",
     "Dias_Atraso", "Antiguedad_Cartera"]
].to_string(index=False))

# TERCERA ACTIVIDAD: CARTERA POR CLIENTE Y PRIORIDAD DE COBRANZA.

# Agrupar las ventas, pagos y saldos pendientes por cliente.
cartera_cliente = analisis.groupby("Nombre_Cliente")[
    ["Total_Venta", "Pagos_Recibidos", "Saldo_Pendiente"]
].sum()

# Ordenar los clientes según su deuda de mayor a menor.
cartera_cliente = cartera_cliente.sort_values(
    "Saldo_Pendiente", ascending=False
)

# Calcular el porcentaje de deuda de cada cliente
# respecto al total de cuentas por cobrar.
cartera_cliente["Porcentaje_Cartera"] = (
    cartera_cliente["Saldo_Pendiente"] /
    cuentas_por_cobrar * 100
).round(2)

# Crear una columna para identificar la prioridad de cobranza.
cartera_cliente["Prioridad_Cobranza"] = "Sin deuda"

# Asignar prioridad baja a los clientes con deuda.
cartera_cliente.loc[
    cartera_cliente["Saldo_Pendiente"] > 0,
    "Prioridad_Cobranza"
] = "Baja"

# Asignar prioridad media cuando la deuda sea de $500 o más.
cartera_cliente.loc[
    cartera_cliente["Saldo_Pendiente"] >= 500,
    "Prioridad_Cobranza"
] = "Media"

# Asignar prioridad alta cuando la deuda sea de $1000 o más.
cartera_cliente.loc[
    cartera_cliente["Saldo_Pendiente"] >= 1000,
    "Prioridad_Cobranza"
] = "Alta"

# Mostrar los resultados de cartera por cliente.
print("\nCARTERA POR CLIENTE")
print(cartera_cliente.to_string())


# CUARTA ACTIVIDAD: VALIDACIÓN DE INDICADORES DE CARTERA.

# Sumar los saldos de las facturas vencidas a más de 60 días.
cartera_mas_60 = analisis.loc[
    analisis["Dias_Atraso"] > 60, "Saldo_Pendiente"
].sum()

# Calcular el porcentaje de cartera vencida a más de 60 días.
porcentaje_mas_60 = cartera_mas_60 / cuentas_por_cobrar * 100

# Verificar que la cartera por cliente coincida
# con el total de cuentas por cobrar.
diferencia_cartera = (
    cuentas_por_cobrar - cartera_cliente["Saldo_Pendiente"].sum()
)

# Mostrar los indicadores y la validación de cartera.
print("\nVALIDACIÓN DE INDICADORES DE CARTERA")
print("Total cuentas por cobrar:", cuentas_por_cobrar)
print("Cartera vencida a más de 60 días:", cartera_mas_60)
print("Porcentaje vencido a más de 60 días:", round(porcentaje_mas_60, 2))
print("Diferencia de cartera:", diferencia_cartera)

# ==================================================
# PASO 8. VISUALIZACIÓN DE DATOS
# ==================================================

# PRIMERA ACTIVIDAD: GRÁFICO DE VENTAS POR CLIENTE.

# Definir el tamaño del gráfico.
plt.figure(figsize=(10, 6))

# Crear un gráfico de barras con las ventas por cliente.
ventas_cliente.plot(kind="bar", color="steelblue")

# Agregar el título del gráfico.
plt.title("Ventas totales por cliente")

# Agregar los nombres de los ejes.
plt.xlabel("Clientes")
plt.ylabel("Ventas en USD")

# Girar los nombres de los clientes para facilitar su lectura.
plt.xticks(rotation=45)

# Ajustar el espacio para evitar que se corten los textos.
plt.tight_layout()

# Guardar el gráfico en la carpeta Graficos.
plt.savefig(
    ruta_graficos / "Ventas_por_Cliente.png",
    dpi=300
)

# Mostrar el gráfico en pantalla.
#plt.show()

# Cerrar el gráfico después de visualizarlo.
plt.close()

# SEGUNDA ACTIVIDAD: GRÁFICO DE VENTAS POR PRODUCTO.

# Definir el tamaño del gráfico.
plt.figure(figsize=(10, 6))

# Crear un gráfico de barras con las ventas por producto.
rentabilidad_producto["Total_Venta"].plot(
    kind="bar", color="steelblue"
)

# Agregar el título y los nombres de los ejes.
plt.title("Ventas totales por producto")
plt.xlabel("Productos")
plt.ylabel("Ventas en USD")

# Ajustar las etiquetas y los espacios del gráfico.
plt.xticks(rotation=45)
plt.tight_layout()

# Guardar el gráfico en la carpeta Graficos.
plt.savefig(
    ruta_graficos / "Ventas_por_Producto.png",
    dpi=300
)

# Mostrar y cerrar el gráfico.
#plt.show()
plt.close()


# TERCERA ACTIVIDAD: GRÁFICO DE RENTABILIDAD POR PRODUCTO.

# Ordenar los productos de mayor a menor margen bruto.
margen_producto = rentabilidad_producto["Margen_Bruto"]
margen_producto = margen_producto.sort_values(ascending=False)

# Definir el tamaño del gráfico.
plt.figure(figsize=(10, 6))

# Crear un gráfico de barras con el margen bruto por producto.
margen_producto.plot(kind="bar", color="seagreen")

# Agregar el título y los nombres de los ejes.
plt.title("Rentabilidad por producto")
plt.xlabel("Productos")
plt.ylabel("Margen bruto (%)")

# Ajustar las etiquetas y los espacios del gráfico.
plt.xticks(rotation=45)
plt.tight_layout()

# Guardar el gráfico en la carpeta Graficos.
plt.savefig(
    ruta_graficos / "Rentabilidad_por_Producto.png",
    dpi=300
)

# Mostrar y cerrar el gráfico.
#plt.show()
plt.close()

# CUARTA ACTIVIDAD: GRÁFICO DE CARTERA POR CLIENTE.

# Definir el tamaño del gráfico.
plt.figure(figsize=(10, 6))

# Crear un gráfico de barras con los saldos por cliente.
cartera_cliente["Saldo_Pendiente"].plot(
    kind="bar", color="indianred"
)

# Agregar el título y los nombres de los ejes.
plt.title("Cuentas por cobrar por cliente")
plt.xlabel("Clientes")
plt.ylabel("Saldo pendiente en USD")

# Ajustar las etiquetas y los espacios.
plt.xticks(rotation=45)
plt.tight_layout()

# Guardar el gráfico en la carpeta Graficos.
plt.savefig(
    ruta_graficos / "Cartera_por_Cliente.png",
    dpi=300
)

# Mostrar y cerrar el gráfico.
#plt.show()
plt.close()


# QUINTA ACTIVIDAD: GRÁFICO DE DISTRIBUCIÓN DE CARTERA.

# Definir el tamaño del gráfico circular.
plt.figure(figsize=(8, 6))

# Crear un gráfico circular con los valores cobrados
# y los valores pendientes de cobro.
plt.pie(
    [pagos_totales, cuentas_por_cobrar],
    labels=["Cartera cobrada", "Cartera pendiente"],
    colors=["seagreen", "indianred"],
    autopct="%1.2f%%"
)

# Agregar el título del gráfico.
plt.title("Distribución de cartera")

# Ajustar los espacios del gráfico.
plt.tight_layout()

# Guardar el gráfico en la carpeta Graficos.
plt.savefig(
    ruta_graficos / "Distribucion_Cartera.png",
    dpi=300
)

# Mostrar y cerrar el gráfico.
#plt.show()
plt.close()


# SEXTA ACTIVIDAD: GRÁFICO DE ANTIGÜEDAD DE CARTERA.

# Seleccionar únicamente las facturas pendientes de cobro.
facturas_con_saldo = analisis[
    analisis["Saldo_Pendiente"] > 0
]

# Agrupar los saldos según su antigüedad.
cartera_antiguedad = facturas_con_saldo.groupby(
    "Antiguedad_Cartera"
)["Saldo_Pendiente"].sum()

# Definir el tamaño del gráfico.
plt.figure(figsize=(10, 6))

# Crear un gráfico de barras con la antigüedad de cartera.
cartera_antiguedad.plot(kind="bar", color="indianred")

# Agregar el título y los nombres de los ejes.
plt.title("Antigüedad de cuentas por cobrar")
plt.xlabel("Antigüedad de cartera")
plt.ylabel("Saldo pendiente en USD")

# Ajustar las etiquetas y los espacios.
plt.xticks(rotation=0)
plt.tight_layout()

# Guardar el gráfico en la carpeta Graficos.
plt.savefig(
    ruta_graficos / "Antiguedad_Cartera.png",
    dpi=300
)

# Mostrar y cerrar el gráfico.
#plt.show()
plt.close()


# ==================================================
# PASO 9. AUTOMATIZACIÓN, EXPORTACIÓN Y VALIDACIÓN FINAL
# ==================================================

# PRIMERA ACTIVIDAD: AUTOMATIZACIÓN DEL PROGRAMA.
# Se comentaron las instrucciones plt.show() del Paso 8
# para generar los gráficos sin abrir ventanas.


# SEGUNDA ACTIVIDAD: EXPORTACIÓN DE RESULTADOS A EXCEL.

# Definir la ubicación y el nombre del archivo Excel.
archivo_resultados = ruta_resultados / "Resultados_Financieros.xlsx"

# Crear un archivo Excel con varias hojas.
with pd.ExcelWriter(archivo_resultados, engine="openpyxl") as writer:

    # Exportar el detalle de las facturas.
    analisis.to_excel(
        writer, sheet_name="Detalle_Facturas", index=False
    )

    # Exportar los indicadores financieros.
    resumen_financiero.to_excel(
        writer, sheet_name="Resumen_Financiero", index=False
    )

    # Exportar las ventas por cliente.
    ventas_cliente.to_excel(
        writer, sheet_name="Ventas_por_Cliente"
    )

    # Exportar las ventas y rentabilidad por producto.
    rentabilidad_producto.to_excel(
        writer, sheet_name="Rentabilidad_Producto"
    )

    # Exportar las ventas por ciudad.
    ventas_ciudad.to_excel(
        writer, sheet_name="Ventas_por_Ciudad"
    )

    # Exportar las ventas por mes.
    ventas_mes.to_excel(
        writer, sheet_name="Ventas_por_Mes"
    )

    # Exportar las cuentas por cobrar por cliente.
    cartera_cliente.to_excel(
        writer, sheet_name="Cartera_por_Cliente"
    )

    # Exportar la antigüedad de cartera.
    cartera_antiguedad.to_excel(
        writer, sheet_name="Antiguedad_Cartera"
    )

# Mostrar un mensaje al finalizar la exportación.
print("\nPASO 9. AUTOMATIZACIÓN Y EXPORTACIÓN")
print("Archivo Excel generado correctamente.")
print("Ubicación:", archivo_resultados)

# TERCERA ACTIVIDAD: VALIDACIÓN FINAL DE INDICADORES FINANCIEROS.

# Mostrar los resultados finales de nuestro análisis.
print("\nVALIDACIÓN FINAL DEL PROYECTO")

# Comparar los resultados de Python con los valores
# obtenidos anteriormente en Excel y SQL.
print("Ventas correctas:", ventas_totales == 7235)
print("Costos correctos:", costos_totales == 5010)
print("Utilidad correcta:", utilidad_bruta == 2225)
print("Pagos correctos:", pagos_totales == 4650)
print("Cartera correcta:", cuentas_por_cobrar == 2585)
print("Margen correcto:", round(margen_bruto, 2) == 30.75)
print("Facturas pagadas correctas:", facturas_pagadas == 2)
print("Facturas pendientes correctas:", facturas_pendientes == 8)
print("Cartera vencida correcta:", cartera_mas_60 == 2585)

# Verificar que la diferencia de conciliación sea cero.
print("Conciliación correcta:", diferencia == 0)



