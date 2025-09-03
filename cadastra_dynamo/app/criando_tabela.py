import boto3

# Conectando ao DynamoDB Local
dynamodb = boto3.resource(
    'dynamodb',
    endpoint_url='http://localhost:8000',  # Aponta para o DynamoDB Local
    region_name='us-west-2',               # Pode ser qualquer região
    aws_access_key_id='fakeMyKeyId',       # Qualquer valor serve localmente
    aws_secret_access_key='fakeSecretAccessKey'
)

# Criando uma tabela de exemplo
table = dynamodb.create_table(
    TableName='MinhaTabela',
    KeySchema=[
        {'AttributeName': 'id', 'KeyType': 'HASH'}
    ],
    AttributeDefinitions=[
        {'AttributeName': 'id', 'AttributeType': 'S'}
    ],
    ProvisionedThroughput={
        'ReadCapacityUnits': 1,
        'WriteCapacityUnits': 1
    }
)

print("Tabela criada com sucesso!")