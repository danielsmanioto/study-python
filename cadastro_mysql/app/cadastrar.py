import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='user',
    password='password',
    database='cadastro',
    port=3306
)
cursor = conn.cursor()

# Dados para inserir
nome = input("Digite o nome: ")
idade = int(input("Digite a idade: "))

sql = "INSERT INTO pessoas (nome, idade) VALUES (%s, %s)"
val = (nome, idade)
cursor.execute(sql, val)
conn.commit()

print("Registro inserido com sucesso!")

cursor.close()
conn.close()