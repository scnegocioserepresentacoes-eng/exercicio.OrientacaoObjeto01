#02 - Crie uma classe Carro que tenha modelo, ano e velocidade Adicione métodos acelerar() e frear().

class Carro:
    def __init__(self, nome, ano):
        self.nome = nome      #Atributo
        self.ano = ano       #Atributo
        self.velocidade = 0   #Atributo


    def acelerar(self):
          self.velocidade += 10
          print(f"{self.nome} está a {self.velocidade} km/h")

    def frear(self):
          self.velocidade -=10
          print(f"{self.nome} reduziu a velocidade {self.velocidade} km/h")

carro1 = Carro("Fusca 1979", 1979)
carro2 = Carro("Gol 1997", 1997)
carro1.acelerar()
carro2.acelerar()
carro2.frear()
