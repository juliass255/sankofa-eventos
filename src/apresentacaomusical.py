from datetime import date
from evento import Evento


class ApresentacaoMusical(Evento):
    def __init__(
        self,
        codigo: str,
        titulo: str,
        data_realizacao: date,
        estilo_musical: str,
        quantidade_artistas: int,
        link_transmissao: str | None = None,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self.__estilo_musical = estilo_musical.strip() if isinstance(estilo_musical, str) else ""
        self.__quantidade_artistas = quantidade_artistas
        # Quando não há transmissão (None), nenhum endereço é armazenado (RN07 / HU-A02)
        if link_transmissao is None:
            self.__link_transmissao = None
        elif isinstance(link_transmissao, str):
            self.__link_transmissao = link_transmissao.strip()
        else:
            self.__link_transmissao = ""

    def obter_estilo_musical(self) -> str:
        return self.__estilo_musical

    def obter_quantidade_artistas(self) -> int:
        return self.__quantidade_artistas

    def possui_transmissao(self) -> bool:
        return self.__link_transmissao is not None and len(self.__link_transmissao) > 0

    def obter_link_transmissao(self) -> str | None:
        return self.__link_transmissao

    def validar_dados(self) -> bool:
        if not super().validar_dados():
            return False
        if len(self.__estilo_musical) == 0:
            return False
        if not isinstance(self.__quantidade_artistas, int) or isinstance(self.__quantidade_artistas, bool):
            return False
        if self.__quantidade_artistas < 0:
            return False
        # Se link_transmissao foi informado (não é None), não pode ser vazio
        if self.__link_transmissao is not None and len(self.__link_transmissao) == 0:
            return False
        return True

    def obter_categoria(self) -> str:
        return "Apresentação Musical"

    def obter_detalhes(self) -> str:
        transmissao = "Sim" if self.possui_transmissao() else "Não"
        return (
            f"Categoria: {self.obter_categoria()}\n"
            f"Estilo musical: {self.__estilo_musical}\n"
            f"Quantidade de artistas participantes: {self.__quantidade_artistas}\n"
            f"Transmissão on-line: {transmissao}"
        )

    def calcular_custo(self) -> float:
        return float(self.__quantidade_artistas * 800.0)
