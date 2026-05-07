class Ingresso:
    def __init__(self, sessao_id, tipo, valor_pago, id=None):
        self.id = id
        self.sessao_id = sessao_id
        self.tipo = tipo
        self.valor_pago = valor_pago

    def __str__(self):
        return f"[{self.id}] Sessão ID: {self.sessao_id} | Tipo: {self.tipo} | R$ {self.valor_pago:.2f}"
