from datetime import date

from src.status_inscricao import StatusInscricao


class Inscricao:
    # Campo estático: compartilhado por todas as inscrições, garante códigos únicos (PB19 e PB20)
    contador = 0

    def __init__(self, participante, evento):
        self._codigo = self.gerar_codigo()
        self._data_inscricao = date.today()  # PB19: data registrada automaticamente
        self._status = StatusInscricao.ATIVA
        self._participante = participante
        self._evento = evento

    def gerar_codigo(self) -> str:
        Inscricao.contador += 1
        return "INS" + str(Inscricao.contador).zfill(3)  # INS001, INS002, ...

    # --- PROPRIEDADES (somente leitura) ---
    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def data_inscricao(self) -> date:
        return self._data_inscricao

    @property
    def status(self) -> StatusInscricao:
        return self._status

    @property
    def participante(self):
        return self._participante

    @property
    def evento(self):
        return self._evento

    def esta_ativa(self) -> bool:
        return self._status == StatusInscricao.ATIVA

    def obter_dados(self) -> str:
        data = self._data_inscricao.strftime("%d/%m/%Y")
        return (
            f"[{self._codigo}] {self._evento.titulo} ({self._evento.codigo}) | "
            f"Participante: {self._participante.nome} | Data: {data} | "
            f"Status: {self._status.value}"
        )

    # --- SOBRECARGA DE OPERADORES ---
    def __eq__(self, outra) -> bool:
        if isinstance(outra, Inscricao):
            return self._codigo == outra.codigo
        return False

    def __hash__(self) -> int:
        return hash(self._codigo)

    def __str__(self) -> str:
        return self.obter_dados()
