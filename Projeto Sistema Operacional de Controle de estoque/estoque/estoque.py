from produto import Produto
import os
import json

class Estoque:
    def __init__ (self):
        self.produtos = {}

    def adicionar_produto(self, produto):
        if produto.codigo in self.produtos:
            print(f"Produto com código {produto.codigo} já existe. Use atualizar_quantidade para modificar.")        
        else:
            self.produtos[produto.codigo] = produto
            print(f"Produto {produto.nome} adicionado com sucesso.")

    def buscar_produto(self, codigo):
        return self.produtos.get(codigo, None)
    
    def atualizar_quantidade(self, codigo, quantidade):
        produto = self.buscar_produto(codigo)
        if produto:
            produto.quantidade += quantidade
            print(f'Quantidade atualizada. Novo estoque: {produto.quantidade}')
        else:
            print(f'Produto com código {codigo} não encontrado.')

    def listar_produtos(self):
        if not self.produtos:
            print("Nenhum produto no estoque.")
        else:
            for produto in self.produtos.values():
                print(produto)

    def remover_produto(self, codigo):
        if codigo in self.produtos:
            del self.produtos[codigo] 
            print(f'Produto com código {codigo} removido do estoque.')
        else:
            print(f'Produto com código {codigo} não encontrado no estoque.')
    
    def salvar_estoque(self, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            dados = [produto.to_dict() for produto in self.produtos.values()]
            json.dump(dados, f, indent=4, ensure_ascii=False)
            print(f'Estoque salvo em {filename}.')
    
    def carregar_estoque(self, filename):        
        if not os.path.exists(filename):
            print(f"Arquivo {filename} não encontrado. Criando um estoque vazio.")
            return

        with open(filename, 'r', encoding='utf-8') as f:
            conteudo = f.read()
            if not conteudo.strip():  # ← verifica se o arquivo está vazio
                print("Arquivo de estoque vazio. Iniciando estoque limpo.")
                return
            dados = json.loads(conteudo)
            for d in dados:
                produto = Produto.from_dict(d)
                self.produtos[produto.codigo] = produto
            print(f'Estoque carregado de {filename}.')