from db.database import get_connection
from model.ingresso import Ingresso


class IngressoRepository:

    def salvar(self, ingresso):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO ingressos (sessao_id, tipo, valor_pago) VALUES (?, ?, ?)",
            (ingresso.sessao_id, ingresso.tipo, ingresso.valor_pago)
        )
        conn.commit()
        conn.close()

    def listar(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, sessao_id, tipo, valor_pago FROM ingressos")
        registros = cursor.fetchall()
        conn.close()
        return [Ingresso(r[1], r[2], r[3], id=r[0]) for r in registros]

    def contar_por_sessao(self, sessao_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM ingressos WHERE sessao_id = ?", (sessao_id,))
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado

    def total_arrecadado_por_sessao(self, sessao_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT SUM(valor_pago) FROM ingressos WHERE sessao_id = ?", (sessao_id,))
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0.0

    def total_arrecadado_por_cinema(self, cinema_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT SUM(i.valor_pago)
            FROM ingressos i
            JOIN sessoes s ON i.sessao_id = s.id
            WHERE s.cinema_id = ?
        """, (cinema_id,))
        resultado = cursor.fetchone()[0]
        conn.close()
        return resultado if resultado else 0.0
