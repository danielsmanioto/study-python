import boto3

# Conectando ao DynamoDB Local
dynamodb = boto3.resource(
    'dynamodb',
    endpoint_url='http://localhost:8000',
    region_name='us-west-2',
    aws_access_key_id='fakeMyKeyId',
    aws_secret_access_key='fakeSecretAccessKey'
)

# Pegando a tabela
table = dynamodb.Table('MinhaTabela')

# Inserindo um item (registro)
item = {
    'id': '1',              # Substitua pelo nome do seu atributo de chave primária
    'nome': 'Daniel',    # Outros atributos que sua tabela tiver
    'idade': 38
}

table.put_item(Item=item)

print("Item inserido com sucesso!")