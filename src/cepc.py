from src.consulta_eventos import ConsultaEventos
from src.evento import Evento


class CEPC(ConsultaEventos):
    def __init__(self):
        self._eventos: list[Evento] = []
        self._participantes = []
        self._inscricoes = []

    def _buscar_evento(self, codigo: str) -> Evento:
        for evento in self._eventos:
            if evento.codigo.lower() == codigo.strip().lower():
                return evento
        raise ValueError(f"Evento com código '{codigo}' não encontrado.")

    # --- PB08: BLOQUEAR CÓDIGO REPETIDO (CASE-INSENSITIVE) ---
    def cadastrar_evento(self, evento: Evento) -> None:
        for existente in self._eventos:
            if existente.codigo.lower() == evento.codigo.lower():
                raise ValueError(f"Já existe um evento cadastrado com o código '{evento.codigo}'.")
        self._eventos.append(evento)

    # --- LISTAGEM GERAL (USADA POR ADMIN PB09 E PARTICIPANTE PB11) ---
    def listar_eventos(self) -> str:
        if not self._eventos:
            return "Nenhum evento cultural cadastrado."
        return "\n".join(evento.obter_dados_basicos() for evento in self._eventos)

    # --- CONSULTA DETALHADA ADMINISTRADOR (PB10) ---
    def consultar_evento_administrador(self, codigo: str) -> str:
        evento = self._buscar_evento(codigo)
        return (
            f"{evento.obter_dados_basicos()}\n"
            f"Detalhes: {evento.obter_detalhes()}"
        )

    # --- CONSULTA DETALHADA PARTICIPANTE (PB12 - JÚLIA) ---
    def consultar_evento_participante(self, codigo: str) -> str:
        evento = self._buscar_evento(codigo)
        situacao = (
            f"{evento.vagas_disponiveis()} vagas disponíveis"
            if evento.possui_vagas()
            else "Esgotado"
        )
        return (
            f"{evento.obter_dados_basicos()}\n"
            f"Detalhes: {evento.obter_detalhes()}\n"
            f"Situação: {situacao}"
        )

    def consultar_custo_evento(self, codigo: str) -> str:
        evento = self._buscar_evento(codigo)
        custo = evento.calcular_custo()
        return f"Evento: {evento.titulo} | Custo estimado: R$ {custo:.2f}"

    # --- CONTRATO ConsultaEventos ---
    def consultar_dados_basicos(self, codigo_evento: str) -> str:
        return self._buscar_evento(codigo_evento).obter_dados_basicos()

    def consultar_vagas(self, codigo_evento: str) -> int:
        return self._buscar_evento(codigo_evento).vagas_disponiveis()

    def possui_vagas(self, codigo_evento: str) -> bool:
        return self._buscar_evento(codigo_evento).possui_vagas()
