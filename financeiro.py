import json
import os

ARQUIVO = "dados.json"

def carregar_dados():
    if not os.path.exists(ARQUIVO):
        return []

    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def salvar_dados(dados):
    with open(ARQUIVO, "w") as f:
        json.dump(dados, f, indent=4)

def adicionar_lancamento(tipo, descricao, valor):
    dados = carregar_dados()
    dados.append({
        "tipo": tipo,
        "descricao": descricao,
        "valor": valor
    })
    salvar_dados(dados)

def listar_lancamentos():
    dados = carregar_dados()
    return dados

def calcular_saldo():
    dados = carregar_dados()
    saldo = 0
    for item in dados:
        if item["tipo"] == "receita":
            saldo += item["valor"]
        else:
            saldo -= item["valor"]
    return saldo