import sqlite3
import pandas as pd #Esta librería se utiliza para la manipulación y análisis de datos
import matplotlib.pyplot as plt #Esta librería se utiliza para crear gráficos y visualizaciones de datos

#Hacemos  la conexion 
conn = sqlite3.connect("D:\JORDANY_GM\SqlLite\Conexion SQL_PYTON/Northwind.db") 
#curso = conn.cursor()
#OBTENIEDO LOS PRODUCTOS PARA RENTABLES
query = ''' 
        SELECT ProductName as Nombre_Producto, SUM(Price * Quantity) AS Rentabilidad
        FROM "OrderDetails" OD 
        JOIN Products P ON OD.ProductID = P.ProductID
        GROUP BY ProductName
        ORDER BY Rentabilidad DESC
        lIMIT 10'''

'''
curso.execute(query)
result = curso.fetchall()
result_pd = pd.DataFrame(result)'''

#Creamos una funcion de pantas que nos ayuda crear el cursos y tambien al mismo tiempo a consultar
#Tambien ejecuta la consulta y cierra las conecciones 
top_products = pd.read_sql_query(query,conn)

#print(top_products)
#Ahora pondremos una grafica con la librerio, colocamos en X y Y las variables de las tablas para que tomen los datos dentro de
#De ahi especificamos sus caracteristicas de la tabla como el tamaño de la pantalla, que tipo de graficas
top_products.plot(x="Nombre_Producto", y="Rentabilidad",kind="bar",figsize=(10,5),legend=False)


#Aqui colocamos las palabras claves que llevara la grafica
plt.title("Los mejores productos vendidos")
plt.ylabel("Rentabilida")
plt.xlabel("Productos")
plt.xticks(rotation=90) #Colocamos la rotacion de las pablas de X para uw eno se encimen entre ella
plt.show()


#OBTENIENDO LOS 10 EMPLEADOS MAS EFECTIVOS
#Con los || uno el nombre y el apellido
query2 = ''' 
        SELECT FirstName || " " || Lastname as Nombre, Count(*) as Total_Pedidos
        FROM "Orders" OD 
        JOIN Employees Emp ON OD.EmployeeID = Emp.EmployeeID
        GROUP BY OD.EmployeeID
        ORDER BY Total_Pedidos DESC
        '''

Top_Employees = pd.read_sql_query(query2,conn)

Top_Employees.plot(x="Nombre", y="Total_Pedidos",kind="bar",figsize=(10,5),legend=False)


#Aqui colocamos las palabras claves que llevara la grafica
plt.title("Los mejores Empleados del año")
plt.ylabel("Total_Pedidos")
plt.xlabel("Nombre_Empleado")
plt.xticks(rotation=80) #Colocamos la rotacion de las pablas de X para uw eno se encimen entre ella
plt.show()

#OBTENIENDO LOS 10 EMPLEADOS QUE RECAUDO MAS DINERO CON LA CANTIDAD QUE VENDIO
#Con los || uno el nombre y el apellido
query3 = ''' 
        SELECT FirstName || " " || Lastname as Nombre, 
         sum(Quantity) as Cantidad_Vedida, Price,
							sum(Quantity) * Price as Cantidad_recaudada
							FROM Employees as Emp
							INNER JOIN Orders as O ON Emp.EmployeeID = O.EmployeeID
							INNER JOIN OrderDetails as OD ON OD.OrderID = O.OrderID
							INNER JOIN Products as P ON P.ProductID = OD.ProductID
							GROUP By Emp.EmployeeID
							ORDER BY Cantidad_recaudada DESC
        '''

Top_Employees_Mony = pd.read_sql_query(query3,conn)

Top_Employees_Mony.plot(x="Nombre", y="Cantidad_recaudada",kind="bar",figsize=(10,5),legend=False)


#Aqui colocamos las palabras claves que llevara la grafica
plt.title("Los mejores Empleados que recaudaron mas")
plt.ylabel("Cantidad Recaudada")
plt.xlabel("Nombre de Empleado")
plt.xticks(rotation=80) #Colocamos la rotacion de las pablas de X para uw eno se encimen entre ella
plt.show()
