from pyspark.sql import SparkSession

# cria uma sessão Spark
spark = SparkSession.builder \
    .appName("HelloWorldPySpark") \
    .master("local[*]") \
    .getOrCreate()

# cria um DataFrame simples (equivalente a uma "tabela")
data = [("Alice", 29), ("Bob", 31), ("Carol", 25), ("Daniel", 38)]
columns = ["Nome", "Idade"]

df = spark.createDataFrame(data, columns)

# mostra os dados
print("🔹 DataFrame criado:")
df.show()

# operações simples
print("🔹 Pessoas com idade > 27 e idade < 37:")
# Pessoas com idade > 27 E nome começando com 'A'
df.filter((df.Idade > 27) & (df.Idade < 37)).show()


# encerra sessão
spark.stop()
