from datetime import date
from src.evento import Evento

class Oficina(Evento):
    def __init__(
        self,
        codigo: str,
        titulo: str,
        data_realizacao: date,
        tema: str,
        instrutor: str,
        horas_praticas: int,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self.__tema = tema.strip() if isinstance(tema, str) else ""
        self.__instrutor = instrutor.strip() if isinstance(instrutor, str) else ""
        self.__horas_praticas = horas_praticas

    def obter_tema(self) -> str:
        return self.__tema

    def obter_instrutor(self) -> str:
        return self.__instrutor

    def obter_horas_praticas(self) -> int:
        return self.__horas_praticas

    def validar_dados(self) -> bool:
        if super().validar_dados() is False:
            return False
        if len(self.__tema) == 0 or len(self.__instrutor) == 0:
            return False
        if not isinstance(self.__horas_praticas, int) or isinstance(self.__horas_praticas, bool):
            return False
        return self.__horas_praticas >= 0

    def obter_categoria(self) -> str:
        return "Oficina"

    def obter_detalhes(self) -> str:
        return (
            f"Categoria: {self.obter_categoria()}\n"
            f"Tema: {self.__tema}\n"
            f"Instrutor responsável: {self.__instrutor}\n"
            f"Horas de atividades práticas: {self.__horas_praticas}h"
        )

    def calcular_custo(self) -> float:
        return float(self.__horas_praticas * 120)
