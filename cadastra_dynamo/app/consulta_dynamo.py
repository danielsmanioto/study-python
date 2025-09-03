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

# Fazendo um scan (SELECT * FROM MinhaTabela)
response = table.scan()
for item in response['Items']:
    print(item)