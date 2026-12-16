from abc import ABC, abstractmethod
from datetime import date


# Classe abstrata: não existe "evento genérico", só Exposicao,
# ApresentacaoMusical e Oficina (RN06).
class Evento(ABC):

    def __init__(self, codigo, titulo, data_realizacao, duracao=0, capacidade_maxima=0):
        self._codigo = codigo.strip()
        self._titulo = titulo.strip()
        self._data_realizacao = data_realizacao
        self._duracao = duracao
        self._capacidade_maxima = capacidade_maxima
        self._inscricoes = []  # agregação: o evento guarda as suas inscrições

    # ---------- getters ----------
    def get_codigo(self):
        return self._codigo

    def get_titulo(self):
        return self._titulo

    def get_data_realizacao(self):
        return self._data_realizacao

    def get_duracao(self):
        return self._duracao

    def get_capacidade_maxima(self):
        return self._capacidade_maxima

    # ---------- validação (RN09) ----------
    # Retorna True ou False, sem lançar exceção (como no estudo de caso ICDev).
    def _quantidade_valida(self, valor):
        return isinstance(valor, int) and valor >= 0

    def validar_dados(self):
        if self._codigo == "" or self._titulo == "":
            return False
        if not isinstance(self._data_realizacao, date):
            return False
        if not self._quantidade_valida(self._duracao):
            return False
        if not self._quantidade_valida(self._capacidade_maxima):
            return False
        return True

    # ---------- inscrições e vagas ----------
    def adicionar_inscricao(self, inscricao):
        self._inscricoes.append(inscricao)

    # RN08: somente inscrições ativas ocupam vagas
    def obter_inscricoes_ativas(self):
        ativas = []
        for inscricao in self._inscricoes:
            if inscricao.esta_ativa():
                ativas.append(inscricao)
        return ativas

    # True se o participante tem inscrição ATIVA neste evento
    def possui_inscricao(self, participante):
        for inscricao in self._inscricoes:
            if inscricao.get_participante() == participante and inscricao.esta_ativa():
                return True
        return False

    def vagas_disponiveis(self):
        vagas = self._capacidade_maxima - len(self.obter_inscricoes_ativas())
        if vagas < 0:
            return 0
        return vagas

    def possui_vagas(self):
        return self.vagas_disponiveis() > 0

    def obter_dados_basicos(self):
        data = self._data_realizacao.strftime("%d/%m/%Y")
        return (f"[{self._codigo}] {self._titulo} ({self.obter_categoria()}) | "
                f"Data: {data} | Duração: {self._duracao}h | "
                f"Vagas: {self.vagas_disponiveis()}/{self._capacidade_maxima}")

    # Dois eventos são iguais quando têm o mesmo código (RN01)
    def __eq__(self, outro):
        if isinstance(outro, Evento):
            return self._codigo.lower() == outro.get_codigo().lower()
        return False

    def __str__(self):
        return self.obter_dados_basicos()

    # ---------- métodos abstratos (cada subclasse implementa) ----------
    @abstractmethod
    def obter_categoria(self):
        pass

    @abstractmethod
    def obter_detalhes(self):
        pass

    @abstractmethod
    def calcular_custo(self):
        pass
