import sqlite3  #Importa la librería sqlite3 para manejar bases de datos SQLite
import pandas as pd #Importa la librería pandas para manipulación de datos

#-------------Esta es la mejor forma para hacer la conexion
with sqlite3.connect("D:\JORDANY_GM\SqlLite\Conexion SQL_PYTON/Northwind.db") as conn:
    cursor = conn.cursor()                    #Crea un cursor para ejecutar comandos SQL en la base de datos

    cursor.execute('SELECT LastName, FirstName FROM Employees') #Ejecuta una consulta SQL para seleccionar todos los registros de la tabla 'Employees'
    result = cursor.fetchall()                #Obtiene todos los resultados de la consulta ejecutada
    result_df = pd.DataFrame(result)          #Convierte los resultados en un DataFrame de pandas para facilitar su manipulación
    #Con with no es necesario cerrar la conexion
    
print(result_df)


"""""
ESTA ES LA SEGUNDA FORMA DE HACER LA CONEXION
conn = sqlite3.connect("Northwind.db") #Establece una conexión a la base de datos SQLite llamada 'Northwind.db'
cursor = conn.cursor() #Crea un cursor para ejecutar comandos SQL en la base de datos

cursor.execute("Select * from Employees") #Ejecuta una consulta SQL para seleccionar todos los registros de la tabla 'Employees'
result = cursor.fetchall() #Obtiene todos los resultados de la consulta ejecutada
result_df = pd.DataFrame(result) #Convierte los resultados en un DataFrame de pandas para facilitar su manipulación

print(result_df) """