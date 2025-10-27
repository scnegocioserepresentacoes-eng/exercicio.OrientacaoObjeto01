#10. Crie uma classe Retangulo com base e altura e método area().

class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        
        return self.base * self.altura

ret1 = Retangulo(10, 4)
print(f"Base: {ret1.base}")
print(f"Altura: {ret1.altura}")
print(f"Área do retângulo: {ret1.area()}")
