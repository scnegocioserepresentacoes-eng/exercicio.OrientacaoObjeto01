#4. Crie uma classe Animal com método falar().

class Animal:
    def emitir_som(self):
      print("Som generico")

class Cachorro(Animal):
    def emitir_som(self):
      print("Au au")

class Gato(Animal):
    def emitir_som(self):
      print("Miau!")

animais = [Cachorro(),Gato(),Animal()]

for a in animais:
   a.emitir_som()