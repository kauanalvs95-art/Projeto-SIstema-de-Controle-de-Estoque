class Produto:
    def __init__(self, nome, preco, quantidade, codigo):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        self.codigo = codigo

    def __str__(self):
        cabecalho =f"{'Produto'.ljust(15)} | {'Preço'.ljust(15)} | {'Quantidade'.ljust(15)} | {'Código'.ljust(15)}"
        linha = f"{self.nome.ljust(15)} | {str(self.preco).ljust(15)} | {str(self.quantidade).ljust(15)} | {self.codigo}"
        return f"{cabecalho}\n{linha}"

    def to_dict(self):
        return {
            'nome': self.nome,
            'preco': self.preco,
            'quantidade': self.quantidade,
            'codigo': self.codigo
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            nome=data['nome'],
            preco=data['preco'],
            quantidade=data['quantidade'],
            codigo=data['codigo']
        )