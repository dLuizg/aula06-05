class Filme:
    def __init__(self, titulo, duracao, genero, classificacao, id=None):
        self.id = id
        self.titulo = titulo
        self.duracao = duracao
        self.genero = genero
        self.classificacao = classificacao

    def __str__(self):
        return f"[{self.id}] {self.titulo} ({self.genero}) | {self.duracao} min | {self.classificacao}"
