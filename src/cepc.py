from src.apresentacaomusical import ApresentacaoMusical
from src.consulta_eventos import ConsultaEventos
from src.evento import Evento
from src.inscricao import Inscricao
from src.participante import Participante


class CEPC(ConsultaEventos):
    """Classe controladora: guarda os dados em memória e aplica as regras de negócio.

    As operações que alteram dados retornam True ou False e guardam uma
    mensagem explicando o resultado, que o menu mostra com obter_mensagem().
    """

    def __init__(self):
        self._eventos: list[Evento] = []
        self._participantes: list[Participante] = []
        self._inscricoes: list[Inscricao] = []
        self._ultima_mensagem = ""

    def obter_mensagem(self) -> str:
        return self._ultima_mensagem

    # BUSCAS (uso interno) 
    def _buscar_evento(self, codigo: str):
        for evento in self._eventos:
            if evento.codigo.lower() == codigo.strip().lower():
                return evento
        return None

    def _buscar_participante(self, codigo: str):
        for participante in self._participantes:
            if participante.codigo.lower() == codigo.strip().lower():
                return participante
        return None

    def _buscar_inscricao(self, codigo: str):
        for inscricao in self._inscricoes:
            if inscricao.codigo.lower() == codigo.strip().lower():
                return inscricao
        return None

    def _possui_inscricao_ativa(self, participante, evento) -> bool:
        for inscricao in self._inscricoes:
            if inscricao.participante == participante and inscricao.evento == evento and inscricao.esta_ativa():
                return True
        return False

    #  EVENTOS (Sprint 2) 
    # PB05 a PB08
    def cadastrar_evento(self, evento: Evento) -> bool:
        if not evento.validar_dados():
            self._ultima_mensagem = "Cadastro não realizado: dados do evento inválidos."
            return False
        if self._buscar_evento(evento.codigo) is not None:
            self._ultima_mensagem = f"Cadastro não realizado: já existe um evento com o código '{evento.codigo}'."
            return False
        self._eventos.append(evento)
        self._ultima_mensagem = f"Evento '{evento.titulo}' cadastrado com sucesso."
        return True

    # PB09 e PB11 (HU-A05: em ordem de data, usando o __lt__ de Evento)
    def listar_eventos(self) -> str:
        if not self._eventos:
            return "Nenhum evento cultural cadastrado."
        texto = "=== PROGRAMAÇÃO DE EVENTOS ===\n"
        for evento in sorted(self._eventos):
            texto += evento.obter_dados_basicos() + "\n"
        return texto

    # PB10 / HU-A06
    def consultar_evento_administrador(self, codigo: str) -> str:
        evento = self._buscar_evento(codigo)
        if evento is None:
            return f"Evento '{codigo}' não encontrado."
        texto = evento.obter_dados_basicos() + "\n" + evento.obter_detalhes() + "\n"
        texto += f"Capacidade máxima: {evento.capacidade_maxima}\n"
        texto += f"Vagas disponíveis: {evento.vagas_disponiveis()}\n"
        if isinstance(evento, ApresentacaoMusical) and evento.possui_transmissao():
            texto += f"Link de transmissão: {evento.obter_link_transmissao()}\n"
        return texto

    # PB12 (o participante não vê o link de transmissão aqui)
    def consultar_evento_participante(self, codigo: str) -> str:
        evento = self._buscar_evento(codigo)
        if evento is None:
            return f"Evento '{codigo}' não encontrado."
        if evento.capacidade_maxima == 0:
            situacao = "Evento sem vagas para inscrição"
        elif evento.possui_vagas():
            situacao = f"{evento.vagas_disponiveis()} vaga(s) disponível(is)"
        else:
            situacao = "Esgotado"
        return evento.obter_dados_basicos() + "\n" + evento.obter_detalhes() + f"\nSituação: {situacao}\n"

    # PARTICIPANTES (Sprint 3) 
    # PB13 e PB14
    def cadastrar_participante(self, participante: Participante) -> bool:
        if not participante.validar_dados():
            self._ultima_mensagem = (
                "Cadastro não realizado: preencha código, nome, e-mail e telefone, "
                "e informe um e-mail válido (ex.: nome@email.com)."
            )
            return False
        if self._buscar_participante(participante.codigo) is not None:
            self._ultima_mensagem = (
                f"Cadastro não realizado: já existe um participante com o código '{participante.codigo}'."
            )
            return False
        self._participantes.append(participante)
        self._ultima_mensagem = f"Participante '{participante.nome}' cadastrado com sucesso."
        return True

    # PB36: o participante entra no sistema apenas com o código
    def identificar_participante(self, codigo: str) -> bool:
        participante = self._buscar_participante(codigo)
        if participante is None:
            self._ultima_mensagem = f"Participante '{codigo}' não encontrado. Procure o administrador."
            return False
        self._ultima_mensagem = f"Bem-vindo(a), {participante.nome}!"
        return True

    # PB15 / HU-A08
    def listar_participantes(self) -> str:
        if not self._participantes:
            return "Nenhum participante cadastrado."
        texto = "=== PARTICIPANTES CADASTRADOS ===\n"
        for participante in self._participantes:
            texto += participante.obter_dados() + "\n"
        return texto

    # INSCRIÇÕES (Sprint 3)
    # PB16 a PB20
    def realizar_inscricao(self, cod_participante: str, cod_evento: str) -> bool:
        participante = self._buscar_participante(cod_participante)
        evento = self._buscar_evento(cod_evento)

        if participante is None:
            self._ultima_mensagem = f"Inscrição não realizada: participante '{cod_participante}' não encontrado."
            return False
        if evento is None:
            self._ultima_mensagem = f"Inscrição não realizada: evento '{cod_evento}' não encontrado."
            return False
        if not evento.possui_vagas():  # PB17 / RN02
            self._ultima_mensagem = f"Inscrição não realizada: o evento '{evento.titulo}' não tem vagas disponíveis."
            return False
        if self._possui_inscricao_ativa(participante, evento):  # PB18 / RN03
            self._ultima_mensagem = f"Inscrição não realizada: você já está inscrito(a) em '{evento.titulo}'."
            return False

        inscricao = Inscricao(participante, evento)  # PB19: código e data gerados automaticamente
        if self._buscar_inscricao(inscricao.codigo) is not None:  # PB20 / RN01
            self._ultima_mensagem = "Inscrição não realizada: código de inscrição repetido."
            return False

        self._inscricoes.append(inscricao)
        evento.adicionar_inscricao(inscricao)
        data = inscricao.data_inscricao.strftime("%d/%m/%Y")
        self._ultima_mensagem = (
            f"Inscrição {inscricao.codigo} realizada em {data} no evento '{evento.titulo}'."
        )
        return True

    # CONSULTA EXTERNA (interface ConsultaEventos) 
    def consultar_dados_basicos(self, codigo_evento: str) -> str:
        evento = self._buscar_evento(codigo_evento)
        if evento is None:
            return f"Evento '{codigo_evento}' não encontrado."
        return evento.obter_dados_basicos()

    def consultar_vagas(self, codigo_evento: str) -> int:
        evento = self._buscar_evento(codigo_evento)
        if evento is None:
            return 0
        return evento.vagas_disponiveis()

    def possui_vagas(self, codigo_evento: str) -> bool:
        evento = self._buscar_evento(codigo_evento)
        if evento is None:
            return False
        return evento.possui_vagas()
