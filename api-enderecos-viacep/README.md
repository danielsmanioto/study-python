# 🏠 API ViaCEP - Consulta de Endereços por CEP

Integração com a API pública [ViaCEP](https://viacep.com.br/) para buscar endereços brasileiros consultando CEP.

---

## 📋 O que é ViaCEP?

ViaCEP é um webservice **gratuito** que retorna dados sobre endereços brasileiros a partir de um CEP fornecido.

- ✅ **Gratuito** - Sem necessidade de API key
- ✅ **Rápido** - Resposta em milissegundos
- ✅ **Confiável** - Mantido pelo Governo
- ✅ **Sem autenticação** - Público
- ✅ **JSON** - Fácil de usar

---

## 🚀 Quick Start

### 1. Instalar Dependências

```bash
pip install requests
```

### 2. Executar o Programa

```bash
python main.py
```

### 3. Exemplos de Uso

```python
from main import ViaCEPClient

# Buscar um CEP
resultado = ViaCEPClient.buscar_endereco("01310-100")
print(resultado)

# Buscar múltiplos CEPs
ceps = ["01310-100", "20040-020", "30130-100"]
resultados = ViaCEPClient.buscar_multiplos_ceps(ceps)

# Formatar endereço
endereco_formatado = ViaCEPClient.formatar_endereco(resultado)
print(endereco_formatado)
```

---

## 📖 API ViaCEP - Formato de Resposta

### URL da API

```
https://viacep.com.br/ws/{cep}/json
```

### Exemplo de Requisição

```bash
curl "https://viacep.com.br/ws/01310100/json"
```

### Resposta (Sucesso)

```json
{
  "cep": "01310-100",
  "logradouro": "Avenida Paulista",
  "complemento": "lado par",
  "bairro": "Bela Vista",
  "localidade": "São Paulo",
  "uf": "SP",
  "ibge": "3550308",
  "gia": "",
  "ddd": "11",
  "siafi": "7107"
}
```

### Resposta (CEP Não Encontrado)

```json
{
  "erro": true
}
```

---

## 🎯 Funcionalidades Implementadas

### ✅ `ViaCEPClient.buscar_endereco(cep: str)`

Busca um endereço por CEP.

```python
resultado = ViaCEPClient.buscar_endereco("01310-100")
# Retorna: Dict com dados ou None

# Aceita com ou sem hífen
ViaCEPClient.buscar_endereco("01310100")  # ✅
ViaCEPClient.buscar_endereco("01310-100") # ✅
```

**Tratamento de Erros:**
- ❌ CEP inválido (não é 8 dígitos)
- ❌ CEP não encontrado
- ❌ Timeout na requisição
- ❌ Erro de conexão

### ✅ `ViaCEPClient.buscar_multiplos_ceps(ceps: list)`

Busca múltiplos CEPs de uma vez.

```python
ceps = ["01310-100", "20040-020", "30130-100"]
resultados = ViaCEPClient.buscar_multiplos_ceps(ceps)

# Retorna: Dict {cep: dados}
```

### ✅ `ViaCEPClient.formatar_endereco(dados: Dict)`

Formata dados do endereço em uma string legível.

```python
endereco = ViaCEPClient.formatar_endereco(resultado)
print(endereco)
```

Saída:
```
╔══════════════════════════════════════════╗
║ ENDEREÇO ENCONTRADO                      ║
╠══════════════════════════════════════════╣
║ CEP:        01310-100                   ║
║ Logradouro: Avenida Paulista            ║
║ Bairro:     Bela Vista                  ║
║ Cidade:     São Paulo                   ║
║ Estado:     SP                          ║
║ DDD:        11                          ║
╚══════════════════════════════════════════╝
```

---

## 📊 CEPs Famosos para Testar

| Local | CEP | Cidade |
|-------|-----|--------|
| Avenida Paulista | 01310-100 | São Paulo - SP |
| Praia de Copacabana | 20040-020 | Rio de Janeiro - RJ |
| Igreja da Pampulha | 30130-100 | Belo Horizonte - MG |
| Marco Zero | 50010-000 | Recife - PE |
| Pelourinho | 40025-290 | Salvador - BA |

---

## 🔍 Conceitos Aprendidos

Este projeto demonstra:

- ✅ **Requisições HTTP** com `requests`
- ✅ **Tratamento de erros** (timeout, conexão)
- ✅ **Type hints** em Python
- ✅ **Trabalho com APIs** (REST)
- ✅ **JSON** parsing
- ✅ **Validação de dados** de entrada
- ✅ **Docstrings** e comentários
- ✅ **Classes estáticas** com métodos
- ✅ **Formatação de strings**

---

## 🚨 Limitações e Considerações

1. **API Pública** - Sem SLA (garantia de disponibilidade)
2. **Sem Autenticação** - Limite de requisições pode existir
3. **Apenas CEP** - Não busca por endereço
4. **Base Desatualizada** - Pode haver atrasos em atualizações
5. **Sem Número** - Retorna apenas o logradouro

---

## 🔗 Links Úteis

- [Site ViaCEP](https://viacep.com.br/)
- [Documentação](https://viacep.com.br/pagina/historia/)
- [Requests Library](https://docs.python-requests.org/)

---

## 💡 Ideias para Expandir

- [ ] Salvar consultas em banco de dados
- [ ] Integrar com FastAPI/Flask
- [ ] Cache de requisições
- [ ] Validação de CEP com regex
- [ ] Exportar para CSV/Excel
- [ ] Interface com Tkinter
- [ ] Testes unitários com pytest
- [ ] Tratamento de rate limit

---

**Criado em:** 2026-03-11  
**Linguagem:** Python 3.11+  
**API:** ViaCEP (Pública e Gratuita)
