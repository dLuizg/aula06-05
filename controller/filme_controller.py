class FilmeController:

    def __init__(self, service):
        self.service = service

    def request_cadastrar(self, titulo, duracao, genero, classificacao):
        try:
            self.service.cadastrar_filme(titulo, duracao, genero, classificacao)
            return {"mensagem": "Filme cadastrado com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_listar(self):
        try:
            filmes = self.service.listar_filmes()
            return [
                {"id": f.id, "titulo": f.titulo, "duracao": f.duracao,
                 "genero": f.genero, "classificacao": f.classificacao}
                for f in filmes
            ]
        except Exception as e:
            return {"erro": str(e)}
