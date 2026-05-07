class IngressoController:

    def __init__(self, service):
        self.service = service

    def request_vender(self, sessao_id, tipo):
        try:
            self.service.vender_ingresso(sessao_id, tipo)
            return {"mensagem": f"Ingresso ({tipo}) vendido com sucesso!"}
        except ValueError as e:
            return {"erro": str(e)}

    def request_listar(self):
        try:
            ingressos = self.service.listar_ingressos()
            return [
                {"id": i.id, "sessao_id": i.sessao_id,
                 "tipo": i.tipo, "valor_pago": i.valor_pago}
                for i in ingressos
            ]
        except Exception as e:
            return {"erro": str(e)}

    def request_total_por_sessao(self, sessao_id):
        try:
            total = self.service.total_arrecadado_por_sessao(sessao_id)
            vendidos = self.service.ingressos_vendidos_por_sessao(sessao_id)
            return {"sessao_id": int(sessao_id), "ingressos_vendidos": vendidos, "total_arrecadado": total}
        except Exception as e:
            return {"erro": str(e)}

    def request_total_por_cinema(self, cinema_id):
        try:
            total = self.service.total_arrecadado_por_cinema(cinema_id)
            return {"cinema_id": int(cinema_id), "total_arrecadado": total}
        except Exception as e:
            return {"erro": str(e)}
