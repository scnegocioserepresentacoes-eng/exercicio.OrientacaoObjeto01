#6. Crie uma classe Livro com título, autor e método exibir_detalhes().

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def exibir_detalhes(self):
        
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")


livro1 = Livro("Minha Vida!", "Sergio Cecilio")
livro1.exibir_detalhes()
