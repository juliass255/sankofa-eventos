from src.evento import Evento
from src.consulta_eventos import ConsultaEventos


class CEPC(ConsultaEventos):
    def __init__(self):
        self._eventos = []
        self._participantes = []
        self._inscricoes = []

    def _buscar_evento(self, codigo: str) -> Evento:
        for evento in self._eventos:
            if evento.codigo.lower() == codigo.strip().lower():
                return evento
        raise ValueError(f"Evento com código '{codigo}' não encontrado.")

    # --- PB08: BLOQUEAR CÓDIGO REPETIDO ---
    def cadastrar_evento(self, novo_evento: Evento) -> None:
        for evento in self._eventos:
            if evento.codigo.lower() == novo_evento.codigo.lower():
                raise ValueError(f"Já existe um evento cadastrado com o código '{novo_evento.codigo}'.")
        self._eventos.append(novo_evento)

    # --- CONSULTAS DO ADMINISTRADOR (Base para João - PB09 e PB10) ---
    def listar_eventos_admin(self) -> str:
        if not self._eventos:
            return "Nenhum evento cadastrado."
        return "\n".join(e.obter_dados_basicos() for e in self._eventos)

    def consultar_detalhes_admin(self, codigo_evento: str) -> str:
        evento = self._buscar_evento(codigo_evento)
        return (
            f"{evento.obter_dados_basicos()}\n"
            f"Detalhes: {evento.obter_detalhes()}"
        )

    # --- CONSULTAS DO PARTICIPANTE (PB11 e PB12 - Júlia) ---
    def listar_programacao_participante(self) -> str:
        if not self._eventos:
            return "Nenhum evento disponível na programação."
        return "\n".join(e.obter_dados_basicos() for e in self._eventos)

    def consultar_detalhes_participante(self, codigo_evento: str) -> str:
        evento = self._buscar_evento(codigo_evento)
        situacao = (
            f"{evento.vagas_disponiveis()} vagas disponíveis"
            if evento.possui_vagas()
            else "Esgotado"
        )
        return (
            f"{evento.obter_dados_basicos()}\n"
            f"Detalhes públicos: {evento.obter_detalhes()}\n"
            f"Situação: {situacao}"
        )

    # --- MÉTODOS DE ConsultaEventos ---
    def consultar_dados_basicos(self, codigo_evento: str) -> str:
        return self._buscar_evento(codigo_evento).obter_dados_basicos()

    def consultar_vagas(self, codigo_evento: str) -> int:
        return self._buscar_evento(codigo_evento).vagas_disponiveis()

    def possui_vagas(self, codigo_evento: str) -> bool:
        return self._buscar_evento(codigo_evento).possui_vagas()
