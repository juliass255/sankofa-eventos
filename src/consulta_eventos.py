from abc import ABC, abstractmethod


class ConsultaEventos(ABC):
    @abstractmethod
    def consultar_dados_basicos(self, codigo_evento: str) -> str:
        pass

    @abstractmethod
    def consultar_vagas(self, codigo_evento: str) -> int:
        pass

    @abstractmethod
    def possui_vagas(self, codigo_evento: str) -> bool:
        pass
