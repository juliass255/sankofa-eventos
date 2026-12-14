from abc import ABC, abstractmethod
from datetime import date


class Evento(ABC):
    def __init__(
        self,
        codigo: str,
        titulo: str,
        data_realizacao: date,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ):
        self._codigo = ""
        self._titulo = ""
        self._data_realizacao = data_realizacao
        self._duracao = 0
        self._capacidade_maxima = 0
        self._inscricoes = []

        # Encapsulamento via setters
        self.codigo = codigo
        self.titulo = titulo
        self.duracao = duracao
        self.capacidade_maxima = capacidade_maxima
        self._validar_dados_base()

    # --- PROPRIEDADES (GETTERS E SETTERS) 
    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("O código do evento é obrigatório.")
        self._codigo = valor.strip()

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("O título do evento é obrigatório.")
        self._titulo = valor.strip()

    @property
    def data_realizacao(self) -> date:
        return self._data_realizacao

    @property
    def duracao(self) -> int:
        return self._duracao

    @duracao.setter
    def duracao(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("A duração não pode ser negativa.")
        self._duracao = valor

    @property
    def capacidade_maxima(self) -> int:
        return self._capacidade_maxima

    @capacidade_maxima.setter
    def capacidade_maxima(self, valor: int) -> None:
        if valor < 0:
            raise ValueError("A capacidade máxima não pode ser negativa.")
        self._capacidade_maxima = valor

    # --- VALIDAÇÃO SEGURA PARA HERANÇA ---
    def _validar_dados_base(self) -> None:
        if not isinstance(self._data_realizacao, date):
            raise ValueError("A data de realização deve ser uma data válida.")

    def validar_dados(self) -> bool:
        self._validar_dados_base()
        return True

    # --- MÉTODOS DE NEGÓCIO ---
    def adicionar_inscricao(self, inscricao) -> None:
        self._inscricoes.append(inscricao)

    def vagas_disponiveis(self) -> int:
        ativas = sum(1 for insc in self._inscricoes if insc.esta_ativa())
        return max(0, self._capacidade_maxima - ativas)

    def possui_vagas(self) -> bool:
        return self.vagas_disponiveis() > 0

    def obter_dados_basicos(self) -> str:
        data_fmt = self._data_realizacao.strftime("%d/%m/%Y")
        return (
            f"[{self._codigo}] {self._titulo} ({self.obter_categoria()}) | "
            f"Data: {data_fmt} | Duração: {self._duracao}h | "
            f"Vagas: {self.vagas_disponiveis()}/{self._capacidade_maxima}"
        )

    # --- SOBRECARGA DE OPERADORES ---
    def __eq__(self, outro) -> bool:
        # Dois eventos são iguais quando têm o mesmo código (RN01)
        if isinstance(outro, Evento):
            return self._codigo.lower() == outro.codigo.lower()
        return False

    def __hash__(self) -> int:
        return hash(self._codigo.lower())

    def __lt__(self, outro) -> bool:
        # Usado pelo sorted() para listar a programação em ordem de data (HU-A05)
        return self._data_realizacao < outro.data_realizacao

    def __str__(self) -> str:
        return self.obter_dados_basicos()

    # --- MÉTODOS ABSTRATOS (OBRIGATÓRIOS NAS SUBCLASSESs DAVI) 
    @abstractmethod
    def obter_categoria(self) -> str:
        pass

    @abstractmethod
    def obter_detalhes(self) -> str:
        pass

    @abstractmethod
    def calcular_custo(self) -> float:
        pass
