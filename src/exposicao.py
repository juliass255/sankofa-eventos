from datetime import date
from src.evento import Evento


class Exposicao(Evento):
    def __init__(
        self,
        codigo: str,
        titulo: str,
        data_realizacao: date,
        quantidade_salas: int,
        quantidade_obras: int,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ):
        # Segue a assinatura da UML. Se Evento.__init__ ainda exigir 'categoria',
        # passe self.obter_categoria() no argumento correspondente do super().__init__.
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self.__quantidade_salas = quantidade_salas
        self.__quantidade_obras = quantidade_obras

    @property
    def quantidade_salas(self) -> int:
        return self.__quantidade_salas

    @property
    def quantidade_obras(self) -> int:
        return self.__quantidade_obras

    def validar_dados(self) -> bool:
        if not super().validar_dados():
            return False
        if not isinstance(self.__quantidade_salas, int) or isinstance(self.__quantidade_salas, bool):
            return False
        if not isinstance(self.__quantidade_obras, int) or isinstance(self.__quantidade_obras, bool):
            return False
        return self.__quantidade_salas >= 0 and self.__quantidade_obras >= 0

    def obter_categoria(self) -> str:
        return "Exposição"

    def obter_detalhes(self) -> str:
        return (
            f"Categoria: {self.obter_categoria()} | "
            f"Salas utilizadas: {self.__quantidade_salas} | "
            f"Obras expostas: {self.__quantidade_obras}"
        )

    def calcular_custo(self) -> float:
        return float((self.__quantidade_salas * 500.0) + (self.__quantidade_obras * 100.0))
