
#5. Crie uma classe Produto com atributos nome e preço. Crie um método desconto(percentual).

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def desconto(self, percentual):
        
        desconto = self.preco * (percentual / 100)
        self.preco -= desconto
        return self.preco



p1 = Produto("Relógio", 100.00)
print(f"Preço original: R${p1.preco:.2f}")

p1.desconto(10)  
print(f"Preço com desconto: R${p1.preco:.2f}")
