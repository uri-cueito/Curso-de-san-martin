import pandas as pd
import matplotlib.pyplot as plt

#------------------------------------------------------Bloque 1: Ejercicios Básicos de Pandas (Familiarización)-----------------------------------------------------------------------------------
#Cargamos el arcivo
df_tienda = pd.read_csv ("clientes_electronica.csv")

print (df_tienda.head (7)) #Muestra las primeras 7 filas
print (df_tienda.tail (3)) #Muestra las ultimas 3 filas
print (df_tienda.columns) #Muestra las columnas 
print (df_tienda.shape) #Muestra la cantidad de filas y columnas
print (df_tienda.describe) #Muestra el resumen estadistico

#Muestra las columnas nombre y apellido
print (df_tienda [["Nombre","Apellido"]])

#Muestra la columna producto comprado
print (df_tienda ["Producto Comprado"])

#Filtrado de filas
print (df_tienda [df_tienda ["Ciudad"] == "Rosario"]) 
print (df_tienda [df_tienda ["Precio Producto"] >  1000]) 
print (df_tienda [df_tienda ["Edad"] < 30])

#-------------------------------------------------Bloque 2: Ejercicios Intermedios de Pandas (Manipulación y Agrupación)----------------------------------------------------------------------
#Columnas Derivada
df_tienda ["Venta Total"] = df_tienda ["Precio Producto"] * df_tienda ["Cantidad"]
print (df_tienda.head ())

#Agrupaciones Simples
productos_vendidos = df_tienda.groupby("Producto Comprado")["Cantidad"].sum ().sort_values(ascending=False)
print(productos_vendidos)

edad_por_ciudad = df_tienda.groupby("Ciudad")["Edad"].mean ()
print(edad_por_ciudad)

ventas_por_ciudad = df_tienda.groupby("Ciudad")["Venta Total"].sum ().sort_values(ascending=False)
print(ventas_por_ciudad)

#Filtrado combinado
print(df_tienda[(df_tienda["Ciudad"] == "Mendoza") & (df_tienda["Cantidad"] > 2)])
print(df_tienda[(df_tienda["Ciudad"] == "Buenos Aires") & (df_tienda["Edad"] > 40)][["Producto Comprado"]])

#----------------------------------------------Bloque 3: Ejercicios de Visualización con Matplotlib (Contando Historias)-----------------------------------------------------------------------
#Grafico de Barras (Ventas por Ciudad)
ventas_por_ciudad.plot(kind="bar", title="Ventas Totales por Ciudad")
plt.xlabel("Ciudad")
plt.ylabel("Venta Total")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

#Productos más vendidos 
cantidad_por_producto = df_tienda.groupby("Producto Comprado")["Cantidad"].sum().sort_values(ascending=False)
top5_productos_mas_vendidos = cantidad_por_producto.head(5)
top5_productos_mas_vendidos.plot(kind="bar", title="Top 5 Productos más Vendidos", color="orange")
plt.xlabel("Producto Comprado")
plt.ylabel("Cantidad Vendida")
plt.tight_layout()
plt.show()

#Distribución de Clientes por Ciudad (Top 3):
clientes_por_ciudad = df_tienda["Ciudad"].value_counts()
top3_ciudades = clientes_por_ciudad.head(3)
top3_ciudades.plot(kind="pie", autopct="%1.1f%%", startangle=90, title="Distribución de Clientes Ciudades (Top 3)")
plt.ylabel("")
plt.tight_layout()
plt.show()

#-----------------------------------------------Bloque 4: Ejercicio Final - Análisis Integrado (Comparación Compleja)-------------------------------------------------------------------------------
#Ventas por Grupo de Edad y por Producto
def grupo_edad(edad):
    if edad < 25:
        return "Menor de 25"
    elif edad <= 40:
        return "25-40 años"
    elif edad <= 60:
        return "41-60 años"
    else:
        return "Mayor de 60" 

df_tienda["Grupo de Edad"] = df_tienda["Edad"].apply(grupo_edad)

#Identifica los 3 productos más caros
productos_mas_caros = df_tienda.groupby("Producto Comprado")["Precio Producto"].max().sort_values(ascending=False).head(3)
print("Productos más caros:\n", productos_mas_caros)

#Filtar el DataFrame para incluir los productos
productos_clave = productos_mas_caros.index.tolist()
df_top_productos = df_tienda[df_tienda["Producto Comprado"].isin(productos_clave)]

#Agrupar los grupos de edad y productos 
ventas_grupo = df_top_productos.groupby(["Producto Comprado", "Grupo de Edad"])["Venta Total"].sum().unstack(fill_value=0)

#Visualizacion: Grafico de barras agrupadas o aplicadas 
ventas_grupo.plot(kind="bar", stacked=True, figsize=(10,7), title="Venta Total por Grupo de Edad, de los 3 Productos Más Caros")
plt.xlabel("Producto Comprado")
plt.ylabel("Venta Total ($)")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()

#Analisis Escrito
#Se puede observa que los grupos de edad 25-40 años y 41-60 años gastan mas en los productos mas caros. En cambio el grupo mayor de 60 tiene una participación menor en estas compras, eso quiere decir que tiene un consuma mas moderado y distinto al resto de las otras edades. Los grupos que compran mas productos caros es entre 25-40 años. El produto mas caro entre los grupos es el mas popular es la camara digital.