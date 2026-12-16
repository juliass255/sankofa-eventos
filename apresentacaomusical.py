from src.evento import Evento


class ApresentacaoMusical(Evento):

    def __init__(self, codigo, titulo, data_realizacao, estilo_musical, quantidade_artistas,
                 link_transmissao=None, duracao=0, capacidade_maxima=0):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self._estilo_musical = estilo_musical.strip()
        self._quantidade_artistas = quantidade_artistas
        # RN07: sem transmissão, nenhum endereço é armazenado (fica None)
        if link_transmissao is None:
            self._link_transmissao = None
        else:
            self._link_transmissao = link_transmissao.strip()

    def get_estilo_musical(self):
        return self._estilo_musical

    def get_quantidade_artistas(self):
        return self._quantidade_artistas

    # Usado pelo administrador (HU-A06): devolve o link sem restrição
    def get_link_transmissao(self):
        return self._link_transmissao

    def possui_transmissao(self):
        return self._link_transmissao is not None and self._link_transmissao != ""

    # Usado pelo participante (PB26 / PB27 / RN05): só devolve o link
    # se o participante tiver inscrição ativa neste evento
    def obter_link_transmissao(self, participante):
        if not self.possui_transmissao():
            return None
        if not self.possui_inscricao(participante):
            return None
        return self._link_transmissao

    def _link_valido(self):
        link = self._link_transmissao
        if " " in link:
            return False
        return link.startswith("http://") or link.startswith("https://")

    def validar_dados(self):
        if not super().validar_dados():
            return False
        if self._estilo_musical == "":
            return False
        if not self._quantidade_valida(self._quantidade_artistas):
            return False
        if self._link_transmissao is not None and not self._link_valido():
            return False
        return True

    def obter_categoria(self):
        return "Apresentação Musical"

    def obter_detalhes(self):
        if self.possui_transmissao():
            transmissao = "Sim"
        else:
            transmissao = "Não"
        return (f"Categoria: {self.obter_categoria()}\n"
                f"Estilo musical: {self._estilo_musical}\n"
                f"Quantidade de artistas participantes: {self._quantidade_artistas}\n"
                f"Transmissão on-line: {transmissao}")

    def calcular_custo(self):
        return self._quantidade_artistas * 800.0
