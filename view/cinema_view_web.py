from flask import Flask, jsonify, request


class CinemaViewWeb:

    def __init__(self, cinema_ctrl, filme_ctrl, sessao_ctrl, ingresso_ctrl):
        self.app = Flask(__name__)
        self.cinema_ctrl = cinema_ctrl
        self.filme_ctrl = filme_ctrl
        self.sessao_ctrl = sessao_ctrl
        self.ingresso_ctrl = ingresso_ctrl
        self._configurar_rotas()

    def _configurar_rotas(self):

        @self.app.route("/cinemas", methods=["GET"])
        def listar_cinemas():
            return jsonify(self.cinema_ctrl.request_listar())

        @self.app.route("/cinemas", methods=["POST"])
        def cadastrar_cinema():
            dados = request.get_json()
            resposta = self.cinema_ctrl.request_cadastrar(
                dados.get("nome"), dados.get("cidade"),
                dados.get("estado"), dados.get("capacidade")
            )
            return jsonify(resposta)

        @self.app.route("/filmes", methods=["GET"])
        def listar_filmes():
            return jsonify(self.filme_ctrl.request_listar())

        @self.app.route("/filmes", methods=["POST"])
        def cadastrar_filme():
            dados = request.get_json()
            resposta = self.filme_ctrl.request_cadastrar(
                dados.get("titulo"), dados.get("duracao"),
                dados.get("genero"), dados.get("classificacao")
            )
            return jsonify(resposta)

        @self.app.route("/sessoes", methods=["GET"])
        def listar_sessoes():
            return jsonify(self.sessao_ctrl.request_listar())

        @self.app.route("/sessoes", methods=["POST"])
        def criar_sessao():
            dados = request.get_json()
            resposta = self.sessao_ctrl.request_criar(
                dados.get("cinema_id"), dados.get("filme_id"),
                dados.get("data"), dados.get("horario"), dados.get("preco_ingresso")
            )
            return jsonify(resposta)

        @self.app.route("/sessoes/<int:sessao_id>/ingressos", methods=["POST"])
        def vender_ingresso(sessao_id):
            dados = request.get_json()
            resposta = self.ingresso_ctrl.request_vender(sessao_id, dados.get("tipo"))
            return jsonify(resposta)

        @self.app.route("/sessoes/<int:sessao_id>/vendas", methods=["GET"])
        def vendas_por_sessao(sessao_id):
            return jsonify(self.ingresso_ctrl.request_total_por_sessao(sessao_id))

        @self.app.route("/cinemas/<int:cinema_id>/vendas", methods=["GET"])
        def vendas_por_cinema(cinema_id):
            return jsonify(self.ingresso_ctrl.request_total_por_cinema(cinema_id))

    def run(self):
        self.app.run(debug=True)
