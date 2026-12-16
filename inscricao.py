from datetime import date


class Inscricao:
    # Campos estáticos: os dois status possíveis de uma inscrição
    ATIVA = "Ativa"
    CANCELADA = "Cancelada"

    # O código é gerado pelo CEPC e a data é registrada automaticamente (PB19)
    def __init__(self, codigo, participante, evento):
        self._codigo = codigo
        self._data_inscricao = date.today()
        self._status = Inscricao.ATIVA
        self._participante = participante
        self._evento = evento

    # ---------- getters ----------
    def get_codigo(self):
        return self._codigo

    def get_data_inscricao(self):
        return self._data_inscricao

    def get_status(self):
        return self._status

    def get_participante(self):
        return self._participante

    def get_evento(self):
        return self._evento

    def esta_ativa(self):
        return self._status == Inscricao.ATIVA

    # HU-A10: a inscrição não é apagada, só muda o status para "Cancelada"
    def cancelar(self):
        if not self.esta_ativa():
            return False
        self._status = Inscricao.CANCELADA
        return True

    def obter_dados(self):
        data = self._data_inscricao.strftime("%d/%m/%Y")
        return (f"[{self._codigo}] {self._evento.get_titulo()} ({self._evento.get_codigo()}) | "
                f"Participante: {self._participante.get_nome()} | Data: {data} | "
                f"Status: {self._status}")

    def __str__(self):
        return self.obter_dados()
