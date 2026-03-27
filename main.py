from fastapi import FastAPI
from pydantic import BaseModel
import json

class Produto(BaseModel):
    nome: str
    quantidade: int

app = FastAPI()

estoque = {
    "arroz": 25,
    "feijao": 18,
    "macarrao": 30,
    "açucar": 20,
    "sal": 15,
    "oleo": 12,
    "cafe": 10,
    "leite": 22,
    "farinha": 14,
    "biscoito": 40,
    "refrigerante": 35,
    "suco": 28,
    "detergente": 16,
    "sabao_em_po": 11,
    "shampoo": 9,
    "condicionador": 7,
    "papel_higienico": 50,
    "escova_de_dente": 13,
    "creme_dental": 19,
    "sabonete": 27
}

def carregar_estoque():
    global estoque
    try:
        with open('estoque.json', 'r') as arquivo:
            estoque = json.load(arquivo)
    except:
        print('Arquivo não encontrado, usando estoque padrão')
    
carregar_estoque()

def salvar_estoque():
    with open('estoque.json', 'w') as arquivo:
        json.dump(estoque, arquivo)

@app.get('/')
def raiz():
    return {'mensagem': 'API de estoque no ar'}

@app.get('/estoque')
def ver_estoque():
    return estoque


@app.get('/produto/{nome}')
def lista_produto(nome: str):
    if nome in estoque:
        return {nome: estoque[nome]}
    else:
        return {'erro': 'produto não econtrado'}
    

#@app.post('/produto')
#def criar_produto(nome: str, quantidade: int):
#    if nome in estoque:
#        return {'mensagem': 'Produto já existe'}
#    else:
#        estoque[nome] = quantidade
#        return {'mensagem': f'Produto {nome} foi adicionado com quantidade {estoque[nome]}'}


@app.post('/produto')
def criar_produto(produto: Produto):
    if produto.nome in estoque:
        return {'mensagem': 'Produto já existe'}
    else:
        estoque[produto.nome] = produto.quantidade

        salvar_estoque()

        return {'mensagem': f'Produto {produto.nome} foi adicionado com quantidade {produto.quantidade}'}
    


    

    


