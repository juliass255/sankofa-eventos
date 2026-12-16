from abc import ABC, abstractmethod


# Interface (contrato) de consulta externa, somente leitura.
# Em Python, uma interface é representada por uma classe abstrata
# que só tem métodos abstratos.
class ConsultaEventos(ABC):

    @abstractmethod
    def consultar_dados_basicos(self, codigo_evento):
        pass

    @abstractmethod
    def consultar_vagas(self, codigo_evento):
        pass

    @abstractmethod
    def possui_vagas(self, codigo_evento):
        pass
