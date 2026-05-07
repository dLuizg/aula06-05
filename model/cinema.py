class Cinema:
    def __init__(self, nome, cidade, estado, capacidade, id=None):
        self.id = id
        self.nome = nome
        self.cidade = cidade
        self.estado = estado
        self.capacidade = capacidade

    def __str__(self):
        return f"[{self.id}] {self.nome} - {self.cidade}/{self.estado} | Cap: {self.capacidade}"
