#9. Crie uma classe Funcionario e uma classe Gerente que herda de Funcionario e adiciona o atributo setor.

class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def exibir_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Salário: R${self.salario:.2f}")

class Gerente(Funcionario):
    def __init__(self, nome, salario, setor):
        super().__init__(nome, salario)  
        self.setor = setor

    def exibir_dados(self):
        
        super().exibir_dados()
        print(f"Setor: {self.setor}")

func1 = Funcionario("Sergio", 2500)
ger1 = Gerente("Julia", 5000, "Recursos Humanos")

print("=== Funcionário ===")
func1.exibir_dados()

print("\n=== Gerente ===")
ger1.exibir_dados()
