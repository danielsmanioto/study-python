"""
Agenda MongoDB - Conexão com banco de dados
Gerencia a conexão com o MongoDB via variáveis de ambiente
"""

import os
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from dotenv import load_dotenv

load_dotenv()


def get_collection() -> Collection:
    """
    Cria e retorna a collection do MongoDB.
    
    Lê as configurações do arquivo .env:
      - MONGO_URI:        URI de conexão (default: mongodb://admin:admin123@localhost:27017/)
      - MONGO_DB:         Nome do banco    (default: agenda)
      - MONGO_COLLECTION: Nome da coleção  (default: contatos)
    
    Returns:
        pymongo.collection.Collection: Objeto de coleção pronto para uso
        
    Raises:
        SystemExit: Se não for possível conectar ao MongoDB
    """
    uri        = os.getenv("MONGO_URI", "mongodb://admin:admin123@localhost:27017/")
    db_name    = os.getenv("MONGO_DB", "agenda")
    col_name   = os.getenv("MONGO_COLLECTION", "contatos")

    try:
        # serverSelectionTimeoutMS evita travar por muito tempo
        client = MongoClient(uri, serverSelectionTimeoutMS=3000)
        
        # Força a tentativa de conexão imediatamente
        client.admin.command("ping")
        
        return client[db_name][col_name]

    except (ConnectionFailure, ServerSelectionTimeoutError):
        print("❌  Não foi possível conectar ao MongoDB.")
        print("    Verifique se o Docker está rodando:")
        print("    $ docker compose up -d")
        raise SystemExit(1)
