#01 - Crie uma classe Pessoa com os atributos nome e idade.


class Pessoa:
    def __init__(self,nome,idade):
        self.nome = nome
        self.idade = idade

class Aluno(Pessoa):
    def __init__(self,nome,idade):
        super().__init__(nome,idade)
       
aluno1 = Aluno("Olá, meu nome é Sergio","e tenho 45 anos")
print(aluno1.nome)
print(aluno1.idade)

