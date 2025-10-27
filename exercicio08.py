#8. Crie uma classe Calculadora com métodos somar, subtrair, multiplicar, dividir.

class Calculadora:
    def somar(self, a, b):
        return a + b

    def subtrair(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            return "Erro: divisão por zero!"
        return a / b



calc = Calculadora()

print("=== Calculadora Simples ===")
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))

print("\nEscolha a operação:")
print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")

opcao = input("Digite o número da operação: ")

if opcao == "1":
    print("Resultado:", calc.somar(a, b))
elif opcao == "2":
    print("Resultado:", calc.subtrair(a, b))
elif opcao == "3":
    print("Resultado:", calc.multiplicar(a, b))
elif opcao == "4":
    print("Resultado:", calc.dividir(a, b))
else:
    print("Opção inválida!")
