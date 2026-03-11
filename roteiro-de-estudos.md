# 🚀 Roteiro de Estudos: Python Senior Level

Um roteiro prático para elevar suas habilidades de Python para o nível senior. Baseado em conceitos fundamentais que todo desenvolvedor experiente deve dominar.

---

## 📋 Índice

1. [Foundation Sólida (Nível Médio → Senior)](#foundation-sólida)
2. [Programação Orientada a Objetos Avançada](#oop-avançada)
3. [Concorrência e Assincronia](#concorrência)
4. [Type Hints e Type Safety](#type-hints)
5. [Testing e Qualidade de Código](#testing)
6. [Design Patterns e Arquitetura](#design-patterns)
7. [Performance e Otimização](#performance)
8. [Trabalho com Dados](#dados)
9. [Web Frameworks Avançado](#web-frameworks)
10. [DevOps e Deployment](#devops)
11. [Recursos Complementares](#recursos)

---

## <a name="foundation-sólida"></a>1. Foundation Sólida (Nível Médio → Senior)

### 1.1 Context Managers (`with`)
**Por que:** Gerenciamento automático de recursos é essencial para código profissional.

```python
# Context Manager customizado
class DatabaseConnection:
    def __enter__(self):
        print("Conectando...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Desconectando...")
        return False

# Uso
with DatabaseConnection() as db:
    # usar conexão
    pass
```

**Estude:**
- `__enter__` e `__exit__`
- `contextlib` module
- `@contextmanager` decorator

---

### 1.2 Decorators Avançados
**Por que:** Decorators são usados em todo código Python profissional.

```python
def timing_decorator(func):
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"Levou {time.time() - start:.2f}s")
        return result
    return wrapper

@timing_decorator
def minha_funcao():
    pass
```

**Estude:**
- Decorators com e sem parâmetros
- `functools.wraps`
- Stacking decorators
- Class decorators

---

### 1.3 Generators e Iterators
**Por que:** Eficiência de memória em processamento de grandes volumes de dados.

```python
# Generator
def contador(max):
    n = 0
    while n < max:
        yield n
        n += 1

# Iterador customizado
class ContagemRegressiva:
    def __init__(self, max):
        self.max = max
        self.current = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current < self.max:
            self.current += 1
            return self.max - self.current
        raise StopIteration
```

**Estude:**
- `yield` e generator expressions
- `__iter__` e `__next__`
- Generator delegation (`yield from`)
- Lazy evaluation

---

### 1.4 Comprehensions Avançadas
**Por que:** Código mais conciso e performático.

```python
# List comprehension
result = [x*2 for x in range(10) if x % 2 == 0]

# Dict comprehension
mapping = {k: v*2 for k, v in {"a": 1, "b": 2}.items()}

# Set comprehension
unique = {len(s) for s in ["hello", "hi", "hey"]}

# Generator expression
gen = (x*2 for x in range(1000000))
```

---

## <a name="oop-avançada"></a>2. Programação Orientada a Objetos Avançada

### 2.1 Herança Múltipla e MRO (Method Resolution Order)
**Por que:** Código reutilizável e estruturas complexas requerem múltipla herança bem feita.

```python
class A:
    def metodo(self):
        print("A")

class B(A):
    def metodo(self):
        print("B")
        super().metodo()

class C(A):
    def metodo(self):
        print("C")
        super().metodo()

class D(B, C):
    pass

# MRO: D -> B -> C -> A
d = D()
d.metodo()
print(D.__mro__)
```

**Estude:**
- C3 Linearization algorithm
- `super()` function
- `__mro__` attribute
- Diamond problem

---

### 2.2 Descriptors
**Por que:** Controle fino sobre acesso a atributos.

```python
class Descriptor:
    def __get__(self, obj, objtype=None):
        print(f"Getting value")
        return obj.__dict__.get('_value', None)
    
    def __set__(self, obj, value):
        if value < 0:
            raise ValueError("Valor negativo não permitido")
        obj.__dict__['_value'] = value
    
    def __delete__(self, obj):
        del obj.__dict__['_value']

class Pessoa:
    idade = Descriptor()
    
    def __init__(self, idade):
        self.idade = idade

# Properties são Descriptors!
class Circulo:
    def __init__(self, raio):
        self._raio = raio
    
    @property
    def raio(self):
        return self._raio
    
    @raio.setter
    def raio(self, value):
        if value <= 0:
            raise ValueError("Raio deve ser positivo")
        self._raio = value
```

**Estude:**
- `__get__`, `__set__`, `__delete__`
- `@property`, `@classmethod`, `@staticmethod`
- Lazy properties
- Validação com descriptors

---

### 2.3 Metaclasses
**Por que:** Customização profunda de como classes são criadas.

```python
class MetaclasseCustomizada(type):
    def __new__(mcs, name, bases, attrs):
        print(f"Criando classe {name}")
        attrs['metodo_adicionado'] = lambda self: "Adicionado pela metaclass"
        return super().__new__(mcs, name, bases, attrs)

class MinhaClasse(metaclass=MetaclasseCustomizada):
    pass

obj = MinhaClasse()
print(obj.metodo_adicionado())
```

**Nota:** Metaclasses são poderosas mas devem ser usadas com moderação.

---

### 2.4 Abstract Base Classes (ABC)
**Por que:** Definir contratos que subclasses devem cumprir.

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def fazer_som(self):
        pass
    
    @abstractmethod
    def mover(self):
        pass

class Cachorro(Animal):
    def fazer_som(self):
        return "Au au"
    
    def mover(self):
        return "Correndo"

# animal = Animal()  # TypeError!
dog = Cachorro()
```

---

## <a name="concorrência"></a>3. Concorrência e Assincronia

### 3.1 Threading vs Multiprocessing
**Por que:** Aplicações modernas precisam fazer múltiplas coisas simultaneamente.

```python
import threading
import multiprocessing
import time

# THREADING (compartilham memória, ideal para I/O)
def tarefa_io():
    print("Iniciando download...")
    time.sleep(2)  # Simula I/O
    print("Download completo!")

threads = [threading.Thread(target=tarefa_io) for _ in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()

# MULTIPROCESSING (processos separados, ideal para CPU)
def tarefa_cpu(n):
    return sum(i**2 for i in range(n))

with multiprocessing.Pool(4) as pool:
    resultados = pool.map(tarefa_cpu, [1000000]*4)
```

**Estude:**
- Thread safety e locks
- GIL (Global Interpreter Lock)
- Race conditions
- Deadlocks e como evitar
- `Queue` para comunicação entre threads/processos

---

### 3.2 Async/Await (asyncio)
**Por que:** A forma moderna e eficiente de lidar com concorrência em I/O.

```python
import asyncio

async def buscar_dados(url):
    print(f"Buscando {url}")
    await asyncio.sleep(2)  # Simula request HTTP
    return f"Dados de {url}"

async def main():
    # Executar concorrentemente
    resultados = await asyncio.gather(
        buscar_dados("https://api1.com"),
        buscar_dados("https://api2.com"),
        buscar_dados("https://api3.com"),
    )
    print(resultados)

asyncio.run(main())
```

**Estude:**
- `async def` e `await`
- `asyncio.gather()`, `asyncio.create_task()`
- Event loops
- Context managers com async (`async with`)
- Timeouts e cancellation

---

### 3.3 Exemplo Prático: Web Scraper Assíncrono

```python
import aiohttp
import asyncio

async def fetch_url(session, url):
    async with session.get(url) as response:
        return await response.text()

async def scrape_urls(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url(session, url) for url in urls]
        return await asyncio.gather(*tasks)

# 10x mais rápido que requisições síncronas!
urls = ["https://example.com"] * 100
resultados = asyncio.run(scrape_urls(urls))
```

---

## <a name="type-hints"></a>4. Type Hints e Type Safety

### 4.1 Type Hints Completos
**Por que:** Código mais seguro e melhor para documentação.

```python
from typing import List, Dict, Optional, Union, Callable, Any

def processar_dados(
    items: List[str],
    config: Dict[str, Any],
    callback: Optional[Callable[[str], None]] = None
) -> Union[Dict[str, int], None]:
    """Processa dados e retorna resultado ou None."""
    resultado: Dict[str, int] = {}
    
    for item in items:
        resultado[item] = len(item)
        if callback:
            callback(item)
    
    return resultado if resultado else None
```

**Estude:**
- `typing` module
- Generics: `List[T]`, `Dict[K, V]`
- `Union`, `Optional`, `Any`
- `Protocol` para duck typing
- `TypeVar` para tipos parametrizados

---

### 4.2 Mypy para Type Checking
**Por que:** Detectar erros de tipo antes de executar código.

```bash
# Instalar
pip install mypy

# Verificar tipos
mypy seu_arquivo.py

# Com strict mode
mypy --strict seu_arquivo.py
```

**Estude:**
- Configuração de mypy
- Type stubs (`.pyi`)
- Ignorar erros específicos (`# type: ignore`)

---

### 4.3 Pydantic para Validação
**Por que:** Validação de dados em tempo de execução com type hints.

```python
from pydantic import BaseModel, validator, Field

class Usuario(BaseModel):
    nome: str
    idade: int = Field(..., gt=0, lt=150)
    email: str
    
    @validator('email')
    def email_valido(cls, v):
        if '@' not in v:
            raise ValueError('Email inválido')
        return v

# Uso
user = Usuario(nome="João", idade=30, email="joao@email.com")
print(user.dict())

# Validação automática
try:
    Usuario(nome="João", idade=-5, email="invalid")
except ValueError as e:
    print(e)
```

---

## <a name="testing"></a>5. Testing e Qualidade de Código

### 5.1 Pytest Avançado
**Por que:** Testes bem escritos salvam tempo de debugging.

```python
# test_minha_app.py
import pytest
from minha_app import somar, dividir

class TestOperacoes:
    def test_somar(self):
        assert somar(2, 2) == 4
    
    @pytest.mark.parametrize("a,b,esperado", [
        (2, 2, 4),
        (0, 0, 0),
        (-1, 1, 0),
    ])
    def test_somar_parametrizado(self, a, b, esperado):
        assert somar(a, b) == esperado
    
    def test_dividir_por_zero(self):
        with pytest.raises(ZeroDivisionError):
            dividir(10, 0)
    
    @pytest.fixture
    def setup_dados(self):
        return {"chave": "valor"}
    
    def test_com_fixture(self, setup_dados):
        assert setup_dados["chave"] == "valor"
```

**Estude:**
- Fixtures
- Parametrização
- Mocking com `unittest.mock`
- Coverage reports
- Test organization e best practices

---

### 5.2 Mocking e Patches
**Por que:** Testar código sem dependências externas.

```python
from unittest.mock import Mock, patch, MagicMock

class TestIntegracao:
    @patch('requests.get')
    def test_fetch_data(self, mock_get):
        # Configurar mock
        mock_get.return_value.json.return_value = {"status": "ok"}
        
        # Seu código
        from seu_modulo import fetch_data
        resultado = fetch_data("https://api.com")
        
        # Verificações
        mock_get.assert_called_once()
        assert resultado["status"] == "ok"
```

---

### 5.3 Code Quality
**Por que:** Código maintível precisa de padrões.

```bash
# Linting
pip install pylint flake8
pylint seu_arquivo.py
flake8 seu_arquivo.py

# Formatação automática
pip install black isort
black seu_arquivo.py
isort seu_arquivo.py

# Type checking
mypy seu_arquivo.py

# Tudo junto
pip install pre-commit
# Configurar hooks pré-commit
```

---

## <a name="design-patterns"></a>6. Design Patterns e Arquitetura

### 6.1 Padrões Essenciais

#### Singleton
```python
class Database:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

db1 = Database()
db2 = Database()
assert db1 is db2  # Mesma instância
```

#### Factory
```python
class DatabaseFactory:
    @staticmethod
    def criar_conexao(tipo: str):
        if tipo == "mysql":
            return MySQLConnection()
        elif tipo == "postgres":
            return PostgresConnection()
        raise ValueError(f"Tipo desconhecido: {tipo}")

conn = DatabaseFactory.criar_conexao("mysql")
```

#### Observer
```python
class EventEmitter:
    def __init__(self):
        self._subscribers = []
    
    def subscribe(self, callback):
        self._subscribers.append(callback)
    
    def emit(self, event):
        for callback in self._subscribers:
            callback(event)

emitter = EventEmitter()
emitter.subscribe(lambda e: print(f"Evento: {e}"))
emitter.emit("novo_dado")
```

#### Strategy
```python
from abc import ABC, abstractmethod

class Pagamento(ABC):
    @abstractmethod
    def processar(self, valor):
        pass

class CartaoCredito(Pagamento):
    def processar(self, valor):
        return f"Processado cartão: {valor}"

class PayPal(Pagamento):
    def processar(self, valor):
        return f"Processado PayPal: {valor}"

class Checkout:
    def __init__(self, estrategia: Pagamento):
        self.estrategia = estrategia
    
    def pagar(self, valor):
        return self.estrategia.processar(valor)

checkout = Checkout(CartaoCredito())
checkout.pagar(100)
```

---

### 6.2 SOLID Principles

- **S**ingle Responsibility: Uma classe, uma responsabilidade
- **O**pen/Closed: Aberto para extensão, fechado para modificação
- **L**iskov Substitution: Subclasses devem ser substituíveis
- **I**nterface Segregation: Interfaces específicas, não genéricas
- **D**ependency Inversion: Depender de abstrações, não implementações

---

### 6.3 Arquitetura em Camadas

```
seu_projeto/
├── domain/           # Lógica de negócio
│   ├── models.py
│   └── repositories.py
├── application/      # Casos de uso
│   └── services.py
├── infrastructure/   # Integrações externas
│   ├── database.py
│   └── external_api.py
├── presentation/     # API/Interface
│   └── routes.py
└── tests/
```

---

## <a name="performance"></a>7. Performance e Otimização

### 7.1 Profiling
**Por que:** Você não pode otimizar o que não mede.

```python
import cProfile
import pstats
from io import StringIO

# Profiling básico
cProfile.run('sua_funcao()')

# Profiling detalhado
pr = cProfile.Profile()
pr.enable()

# Seu código aqui
sua_funcao()

pr.disable()
s = StringIO()
ps = pstats.Stats(pr, stream=s).sort_stats('cumulative')
ps.print_stats(10)  # Top 10
print(s.getvalue())
```

### 7.2 Caching
**Por que:** Evitar computações repetidas.

```python
from functools import lru_cache
import time

@lru_cache(maxsize=128)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Muito mais rápido!
print(fibonacci(35))

# Cache customizado
from functools import wraps

def meu_cache(func):
    cache = {}
    
    @wraps(func)
    def wrapper(*args):
        if args in cache:
            return cache[args]
        resultado = func(*args)
        cache[args] = resultado
        return resultado
    
    return wrapper
```

### 7.3 Otimizações Comuns
```python
# ❌ Lento
resultado = []
for i in range(1000000):
    if i % 2 == 0:
        resultado.append(i * 2)

# ✅ Rápido
resultado = [i * 2 for i in range(1000000) if i % 2 == 0]

# ❌ Lento
s = ""
for i in range(1000):
    s += str(i)

# ✅ Rápido
s = "".join(str(i) for i in range(1000))
```

---

## <a name="dados"></a>8. Trabalho com Dados

### 8.1 NumPy para Arrays
```python
import numpy as np

# Arrays eficientes
arr = np.array([1, 2, 3, 4, 5])
print(arr * 2)  # Operações vetorizadas
print(arr[arr > 2])  # Filtragem

# Matrizes
matrix = np.array([[1, 2], [3, 4]])
print(matrix @ matrix.T)  # Álgebra linear
```

### 8.2 Pandas para DataFrames
```python
import pandas as pd

df = pd.read_csv('dados.csv')

# Agregações
df.groupby('categoria')['valor'].sum()

# Transformações
df['novo_campo'] = df['campo1'] + df['campo2']

# Filtragem complexa
resultado = df[(df['idade'] > 18) & (df['cidade'] == 'São Paulo')]
```

### 8.3 Bancos de Dados com SQLAlchemy
```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

class Usuario(Base):
    __tablename__ = 'usuarios'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50))
    email = Column(String(50), unique=True)

# Conexão
engine = create_engine('sqlite:///database.db')
Base.metadata.create_all(engine)

# Operações
Session = sessionmaker(bind=engine)
session = Session()

novo_usuario = Usuario(nome="João", email="joao@email.com")
session.add(novo_usuario)
session.commit()

usuarios = session.query(Usuario).filter(Usuario.nome.like('%João%')).all()
```

---

## <a name="web-frameworks"></a>9. Web Frameworks Avançado

### 9.1 FastAPI (Recomendado)
```python
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Item(BaseModel):
    nome: str
    preco: float
    descricao: Optional[str] = None

# Dependency Injection
def get_db():
    # Conexão com BD
    return db

@app.get("/items/{item_id}")
async def get_item(item_id: int, db = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item

@app.post("/items")
async def criar_item(item: Item):
    # Type hints automáticos + validação Pydantic
    return item
```

**Estude:**
- Dependency injection
- Middleware customizado
- Background tasks
- WebSockets

### 9.2 Flask Avançado
```python
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite'
db = SQLAlchemy(app)

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80))

@app.before_request
def before_request():
    # Executado antes de cada request
    pass

@app.route('/usuarios', methods=['GET', 'POST'])
def usuarios():
    if request.method == 'POST':
        dados = request.get_json()
        usuario = Usuario(nome=dados['nome'])
        db.session.add(usuario)
        db.session.commit()
        return jsonify(usuario), 201
    
    return jsonify([u.to_dict() for u in Usuario.query.all()])

if __name__ == '__main__':
    app.run(debug=True)
```

---

## <a name="devops"></a>10. DevOps e Deployment

### 10.1 Docker
```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0"]
```

```bash
docker build -t minha_app .
docker run -p 8000:8000 minha_app
```

### 10.2 CI/CD com GitHub Actions
```yaml
name: Tests and Deploy

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt
      - run: pytest
      - run: mypy .

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - uses: actions/checkout@v2
      - run: docker build -t app .
      - run: docker push myregistry/app
```

### 10.3 Logging Profissional
```python
import logging
import logging.config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

logger.info("Aplicação iniciada")
logger.warning("Algo suspeito")
logger.error("Erro detectado")
```

---

## <a name="recursos"></a>11. Recursos Complementares

### 📚 Livros Recomendados
- "Fluent Python" - Luciano Ramalho
- "Effective Python" - Brett Slatkin
- "Clean Code" - Robert C. Martin
- "Design Patterns" - Gang of Four

### 🎓 Cursos
- Real Python (realpython.com)
- Coursera - Python for Everybody
- Udemy - 100 Days of Code

### 🔗 Comunidades
- Python Brasil no Discord
- Stack Overflow
- GitHub (estudar código open source)

### ⚡ Prática
1. Contribuir em projetos open source
2. Refatorar seu código antigo com novos conhecimentos
3. Build projects do zero
4. Code reviews com outros devs

---

## 🎯 Resumo do Roadmap

```
Semana 1-2:   Context Managers, Decorators, Generators
Semana 3-4:   OOP Avançada (Herança, Descriptors)
Semana 5-6:   Type Hints + Pydantic
Semana 7-8:   Threading/Async + Performance
Semana 9-10:  Design Patterns
Semana 11-12: Testing + CI/CD
Semana 13-14: Projetos práticos
```

---

## ✅ Checklist de Competências Senior

- [ ] Dominar context managers e decorators
- [ ] OOP avançada (herança múltipla, descriptors, metaclasses)
- [ ] Async/await e concorrência
- [ ] Type hints e type checking
- [ ] Testes bem estruturados (pytest, mocking)
- [ ] Design patterns conhecidos
- [ ] Performance profiling e otimização
- [ ] SQL/ORM avançado
- [ ] Web frameworks (FastAPI/Flask)
- [ ] Docker e CI/CD
- [ ] Clean code e arquitetura
- [ ] Logging e debugging profissional
- [ ] Segurança (input validation, SQL injection, etc.)

**Bom estudo! 🚀**
