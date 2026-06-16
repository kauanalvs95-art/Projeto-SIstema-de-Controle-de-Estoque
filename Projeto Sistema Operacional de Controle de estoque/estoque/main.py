from produto import Produto
from estoque import Estoque
import os
os.makedirs('dados', exist_ok=True)
ARQUIVO = 'dados/estoque.json'


def exibir_menu():
    print("""
    \n====== Sistema de Estoque ======
    1. Adicionar Produto
    2. Buscar Produto
    3. Atualizar Quantidade
    4. Listar Produtos
    5. Remover Produto
    6. Salvar Estoque
    7. Carregar Estoque
    0. Sair
    """)
    return input("Escolha uma opção: ")

def coletar_dados_produto():
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: "))
    quantidade = int(input("Quantidade do produto: "))
    codigo = input("Código do produto: ")
    return Produto(nome, preco, quantidade, codigo)

estoque = Estoque()
estoque.carregar_estoque(ARQUIVO)


while True:
    opcao = exibir_menu()

    if opcao == '1':
        p = coletar_dados_produto()
        estoque.adicionar_produto(p)
    elif opcao == '2':
        codigo = input('Código do Produto: ')
        p = estoque.buscar_produto(codigo)
        print(p if p else "Produto não encontrado.")
    elif opcao == '3':
        codigo = input("Código: ")
        qtd = int(input("Quantidade (positivo = entrada, negativo = saida): "))
        estoque.atualizar_quantidade(codigo,qtd)
    elif opcao == '4':
        estoque.listar_produtos()
    elif opcao == '5':
        codigo = input('Código: ')
        estoque.remover_produto(codigo)
    elif opcao == '6':
        estoque.salvar_estoque(ARQUIVO)
        print("SALVANDO...")
    elif opcao == '7':
        estoque.carregar_estoque(ARQUIVO)
    elif opcao == '0':
        estoque.salvar_estoque(ARQUIVO)
        print('Saindo...')
        break
    else:
        print('Opção Inválida.')