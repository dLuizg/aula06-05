from model.ingresso import Ingresso


class IngressoService:

    def __init__(self, repository, sessao_repo, cinema_repo):
        self.repository = repository
        self.sessao_repo = sessao_repo
        self.cinema_repo = cinema_repo

    def vender_ingresso(self, sessao_id, tipo):
        sessao = self.sessao_repo.buscar_por_id(int(sessao_id))
        if not sessao:
            raise ValueError("Sessão não encontrada!")

        cinema = self.cinema_repo.buscar_por_id(sessao.cinema_id)
        vendidos = self.repository.contar_por_sessao(int(sessao_id))
        if vendidos >= cinema.capacidade:
            raise ValueError("Sessão esgotada! Não há mais ingressos disponíveis.")

        tipo = tipo.strip().lower()
        if tipo not in ["inteira", "meia"]:
            raise ValueError("Tipo de ingresso inválido! Use 'inteira' ou 'meia'.")

        if tipo == "meia":
            valor_pago = sessao.preco_ingresso / 2
        else:
            valor_pago = sessao.preco_ingresso

        ingresso = Ingresso(int(sessao_id), tipo, valor_pago)
        self.repository.salvar(ingresso)

    def listar_ingressos(self):
        return self.repository.listar()

    def total_arrecadado_por_sessao(self, sessao_id):
        return self.repository.total_arrecadado_por_sessao(int(sessao_id))

    def total_arrecadado_por_cinema(self, cinema_id):
        return self.repository.total_arrecadado_por_cinema(int(cinema_id))

    def ingressos_vendidos_por_sessao(self, sessao_id):
        return self.repository.contar_por_sessao(int(sessao_id))
