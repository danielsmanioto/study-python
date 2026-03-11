"""
Agenda MongoDB - Operações CRUD
Encapsula todas as operações com a coleção de contatos
"""

import re
from datetime import datetime
from typing import Optional
from pymongo.collection import Collection


# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────

def _formatar_telefone(telefone: str) -> str:
    """Remove tudo que não for dígito e retorna limpo."""
    return re.sub(r"\D", "", telefone)


def _validar_telefone(telefone: str) -> bool:
    """Aceita números com 8 a 15 dígitos."""
    limpo = _formatar_telefone(telefone)
    return 8 <= len(limpo) <= 15


def _exibir_contato(contato: dict) -> None:
    """Imprime um contato de forma formatada."""
    print(f"  👤 Nome:     {contato['nome']}")
    print(f"  📞 Telefone: {contato['telefone']}")
    print(f"  🕐 Criado:   {contato['criado_em'].strftime('%d/%m/%Y %H:%M')}")
    print()


# ─────────────────────────────────────────────
# CRUD
# ─────────────────────────────────────────────

def cadastrar(collection: Collection, nome: str, telefone: str) -> bool:
    """
    Cadastra um novo contato.

    - Nome e telefone são obrigatórios.
    - O mesmo nome pode ter múltiplos telefones.
    - O telefone é armazenado somente com dígitos.

    Args:
        collection: Coleção MongoDB
        nome:       Nome do contato (mín. 2 chars)
        telefone:   Telefone com ou sem formatação

    Returns:
        True se inserido, False se inválido
    """
    nome = nome.strip()
    telefone = telefone.strip()

    if len(nome) < 2:
        print("❌  Nome deve ter ao menos 2 caracteres.")
        return False

    if not _validar_telefone(telefone):
        print("❌  Telefone inválido. Use entre 8 e 15 dígitos.")
        return False

    doc = {
        "nome": nome,
        "telefone": _formatar_telefone(telefone),
        "criado_em": datetime.utcnow(),
    }

    collection.insert_one(doc)
    print(f"✅  Contato '{nome}' cadastrado com sucesso!")
    return True


def consultar_por_nome(collection: Collection, nome: str) -> None:
    """
    Busca contatos cujo nome contenha o texto informado (case-insensitive).

    Args:
        collection: Coleção MongoDB
        nome:       Texto para busca parcial no nome
    """
    nome = nome.strip()
    if not nome:
        print("❌  Informe ao menos um caractere para buscar.")
        return

    filtro = {"nome": {"$regex": nome, "$options": "i"}}
    resultados = list(collection.find(filtro, {"_id": 0}).sort("nome", 1))

    if not resultados:
        print(f"🔍  Nenhum contato encontrado para '{nome}'.")
        return

    print(f"\n🔍  {len(resultados)} contato(s) encontrado(s) para '{nome}':\n")
    print("─" * 45)
    for contato in resultados:
        _exibir_contato(contato)


def listar_todos(collection: Collection) -> None:
    """
    Lista todos os contatos em ordem alfabética.

    Args:
        collection: Coleção MongoDB
    """
    total = collection.count_documents({})

    if total == 0:
        print("📭  Nenhum contato cadastrado ainda.")
        return

    print(f"\n📋  Total de contatos: {total}\n")
    print("─" * 45)
    for contato in collection.find({}, {"_id": 0}).sort("nome", 1):
        _exibir_contato(contato)


def deletar_por_nome(collection: Collection, nome: str) -> None:
    """
    Remove todos os contatos cujo nome seja exatamente o informado (case-insensitive).

    Args:
        collection: Coleção MongoDB
        nome:       Nome exato do contato a remover
    """
    nome = nome.strip()
    filtro = {"nome": {"$regex": f"^{re.escape(nome)}$", "$options": "i"}}
    resultado = collection.delete_many(filtro)

    if resultado.deleted_count == 0:
        print(f"❌  Nenhum contato encontrado com o nome '{nome}'.")
    else:
        print(f"🗑️   {resultado.deleted_count} contato(s) removido(s).")
