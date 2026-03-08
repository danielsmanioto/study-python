# Lambda Login — Autenticação com AWS Lambda

Função AWS Lambda em Python para autenticação de usuários com validação básica de credenciais.

## Como funciona

O handler recebe uma requisição HTTP (via API Gateway) com um corpo JSON contendo `username` e `password`. As credenciais são validadas contra um dicionário interno de usuários (demonstração), onde as senhas são armazenadas como hashes SHA-256.

### Fluxo

```
Cliente → API Gateway → Lambda → Resposta HTTP
```

1. O evento chega ao `lambda_handler`.
2. O corpo JSON é extraído e os campos `username` e `password` são lidos.
3. A função `login()` verifica as credenciais no dicionário interno.
4. Uma resposta HTTP com o código de status adequado é retornada.

## Respostas

| Cenário                  | Status HTTP | Mensagem                          |
|--------------------------|-------------|-----------------------------------|
| Credenciais válidas      | `200`       | `Login successful`                |
| Campo ausente            | `400`       | `username and password are required` |
| Corpo JSON inválido      | `400`       | `Invalid request body`            |
| Credenciais inválidas    | `401`       | `Invalid credentials`             |

## Exemplo de requisição

```bash
curl -X POST https://<api-id>.execute-api.<region>.amazonaws.com/<stage>/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### Resposta de sucesso (200)

```json
{
  "message": "Login successful",
  "username": "admin"
}
```

### Resposta de falha (401)

```json
{
  "message": "Invalid credentials"
}
```

## Usuários de demonstração

> **Atenção:** Os usuários abaixo são apenas para demonstração. Em produção, utilize um banco de dados e um algoritmo de hash robusto (ex.: bcrypt com salt).

| Usuário | Senha       |
|---------|-------------|
| admin   | admin123    |
| user1   | password1   |

## Estrutura do projeto

```
lambda-login/
├── lambda_function.py        # Código da função Lambda
├── test_lambda_function.py   # Testes unitários
├── README.md                 # Este arquivo
└── terraform/
    ├── main.tf               # Definição da função Lambda
    ├── iam.tf                # Papel IAM para execução
    ├── variables.tf          # Variáveis de configuração
    └── outputs.tf            # Saídas do Terraform
```

## Executando os testes localmente

```bash
cd lambda-login
python -m unittest test_lambda_function -v
```

## Provisionando na AWS com Terraform

```bash
cd lambda-login/terraform
terraform init
terraform plan
terraform apply
```

> **Importante:** Configure as credenciais da AWS via variáveis de ambiente ou perfil (`~/.aws/credentials`). Não inclua chaves de acesso no código ou nos arquivos Terraform.

## Extensões futuras

- Substituir o dicionário interno por uma consulta ao DynamoDB ou RDS.
- Utilizar bcrypt (com salt por usuário) para hashing de senhas.
- Integrar com AWS Cognito para gerenciamento completo de identidades.
- Adicionar autenticação multifator (MFA).
- Gerar e retornar um token JWT após login bem-sucedido.
