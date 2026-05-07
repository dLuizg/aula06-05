from model.filme import Filme

CLASSIFICACOES_VALIDAS = ["Livre", "10 anos", "12 anos", "14 anos", "16 anos", "18 anos"]


class FilmeService:

    def __init__(self, repository):
        self.repository = repository

    def cadastrar_filme(self, titulo, duracao, genero, classificacao):
        if not titulo or not genero or not classificacao:
            raise ValueError("Título, gênero e classificação são obrigatórios!")
        if int(duracao) <= 0:
            raise ValueError("A duração deve ser maior que zero!")
        if classificacao not in CLASSIFICACOES_VALIDAS:
            raise ValueError(f"Classificação inválida! Use: {', '.join(CLASSIFICACOES_VALIDAS)}")
        filme = Filme(titulo, int(duracao), genero, classificacao)
        self.repository.salvar(filme)

    def listar_filmes(self):
        return self.repository.listar()

    def buscar_filme(self, filme_id):
        filme = self.repository.buscar_por_id(int(filme_id))
        if not filme:
            raise ValueError("Filme não encontrado!")
        return filme
