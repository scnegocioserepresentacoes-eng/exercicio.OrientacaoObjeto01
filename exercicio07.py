#7. Crie uma classe Aluno com nome, nota e método resultado() que diga se passou (nota ≥ 7).

class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota

    def resultado(self):
        
        if self.nota >= 7:
            return f"{self.nome} aprovado com nota {self.nota}."
        else:
            return f"{self.nome} reprovado com nota {self.nota}."


aluno1 = Aluno("Jonas", 8.5)
aluno2 = Aluno("Ricardo", 6.0)

print(aluno1.resultado())
print(aluno2.resultado())
