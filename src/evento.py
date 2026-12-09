from datetime import date


class Evento:
    CATEGORIAS_VALIDAS = ["Exposicao", "ApresentacaoMusical", "Oficina"]

    def __init__(
        self,
        codigo: str,
        titulo: str,
        categoria: str,
        data_realizacao: date,
        duracao: int = 0,
        capacidade_maxima: int = 0,
    ):
        self._codigo = ""
        self._titulo = ""
        self._categoria = ""
        self._data_realizacao = data_realizacao
        self._duracao = 0
        self._capacidade_maxima = 0
        self._inscricoes = []

        # Validações via setters (Encapsulamento - PB08)
        self.codigo = codigo
        self.titulo = titulo
        self.categoria = categoria
        self.duracao = duracao
        self.capacidade_maxima = capacidade_maxima
        self.validar_dados()

    # --- GETTERS E SETTERS ---
    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O código do evento não pode ser vazio.")
        self._codigo = valor.strip()

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O título do evento não pode ser vazio.")
        self._titulo = valor.strip()

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str):
        if valor not in self.CATEGORIAS_VALIDAS:
            raise ValueError(f"Categoria inválida. Escolha entre: {self.CATEGORIAS_VALIDAS}")
        self._categoria = valor

    @property
    def data_realizacao(self) -> date:
        return self._data_realizacao

    @property
    def duracao(self) -> int:
        return self._duracao

    @duracao.setter
    def duracao(self, valor: int):
        if valor < 0:
            raise ValueError("A duração não pode ser negativa.")
        self._duracao = valor

    @property
    def capacidade_maxima(self) -> int:
        return self._capacidade_maxima

    @capacidade_maxima.setter
    def capacidade_maxima(self, valor: int):
        if valor < 0:
            raise ValueError("A capacidade máxima não pode ser negativa.")
        self._capacidade_maxima = valor

    # --- MÉTODOS COMBINADOS NO QUADRO ---
    def validar_dados(self) -> None:
        if not isinstance(self._data_realizacao, date):
            raise ValueError("A data de realização deve ser válida.")

    def vagas_disponiveis(self) -> int:
        return max(0, self._capacidade_maxima - len(self._inscricoes))

    def possui_vagas(self) -> bool:
        return self.vagas_disponiveis() > 0

    def obter_categoria(self) -> str:
        return self._categoria

    def obter_detalhes(self) -> str:
        # Davi completará aqui os detalhes específicos de Exposicao, ApresentacaoMusical e Oficina
        return f"Categoria: {self._categoria}"

    def obter_dados_basicos(self) -> str:
        data_fmt = self._data_realizacao.strftime("%d/%m/%Y")
        return (
            f"[{self._codigo}] {self._titulo} ({self.obter_categoria()}) | "
            f"Data: {data_fmt} | Duração: {self._duracao}h | "
            f"Vagas: {self.vagas_disponiveis()}/{self._capacidade_maxima}"
        )
