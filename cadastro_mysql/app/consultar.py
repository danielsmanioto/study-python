import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='user',
    password='password',
    database='cadastro',
    port=3306
)
cursor = conn.cursor()

cursor.execute("SELECT * FROM pessoas")
resultados = cursor.fetchall()

print("Registros encontrados:")
for row in resultados:
    print(f"ID: {row[0]}, Nome: {row[1]}, Idade: {row[2]}")

cursor.close()
conn.close()