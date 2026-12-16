from src.apresentacaomusical import ApresentacaoMusical
from src.consulta_eventos import ConsultaEventos
from src.inscricao import Inscricao


class CEPC(ConsultaEventos):
    """Camada de domínio: guarda os dados em memória e aplica as regras de negócio.

    As operações que alteram dados retornam True ou False e guardam uma
    mensagem explicando o resultado. O menu mostra essa mensagem com obter_mensagem().
    """

    def __init__(self):
        self._eventos = []
        self._participantes = []
        self._inscricoes = []
        self._proximo_codigo_inscricao = 1
        self._ultima_mensagem = ""

    def obter_mensagem(self):
        return self._ultima_mensagem

    # ==================== buscas (uso interno) ====================
    # As buscas ignoram maiúsculas/minúsculas e espaços nas pontas
    def _buscar_evento(self, codigo):
        for evento in self._eventos:
            if evento.get_codigo().lower() == codigo.strip().lower():
                return evento
        return None

    def _buscar_participante(self, codigo):
        for participante in self._participantes:
            if participante.get_codigo().lower() == codigo.strip().lower():
                return participante
        return None

    def _buscar_inscricao(self, codigo):
        for inscricao in self._inscricoes:
            if inscricao.get_codigo().lower() == codigo.strip().lower():
                return inscricao
        return None

    # PB19 / PB20: código sequencial (INS001, INS002, ...), nunca se repete
    def _gerar_codigo_inscricao(self):
        codigo = "INS" + str(self._proximo_codigo_inscricao).zfill(3)
        self._proximo_codigo_inscricao = self._proximo_codigo_inscricao + 1
        return codigo

    # ==================== eventos ====================
    # PB05 a PB08
    def cadastrar_evento(self, evento):
        if not evento.validar_dados():
            self._ultima_mensagem = "Cadastro não realizado: dados do evento inválidos."
            return False
        if self._buscar_evento(evento.get_codigo()) is not None:
            self._ultima_mensagem = (f"Cadastro não realizado: já existe um evento com o "
                                     f"código '{evento.get_codigo()}'.")
            return False
        # HU-A05: insere na posição certa, assim a lista fica sempre em ordem de data
        posicao = len(self._eventos)
        for i in range(len(self._eventos)):
            if evento.get_data_realizacao() < self._eventos[i].get_data_realizacao():
                posicao = i
                break
        self._eventos.insert(posicao, evento)
        self._ultima_mensagem = f"Evento '{evento.get_titulo()}' cadastrado com sucesso."
        return True

    # PB09 e PB11
    def listar_eventos(self):
        if len(self._eventos) == 0:
            return "Nenhum evento cultural cadastrado."
        texto = "=== PROGRAMAÇÃO DE EVENTOS ===\n"
        for evento in self._eventos:
            texto += evento.obter_dados_basicos() + "\n"   # polimorfismo
        return texto

    # PB10 / HU-A06
    def consultar_evento_administrador(self, codigo):
        evento = self._buscar_evento(codigo)
        if evento is None:
            return f"Evento '{codigo}' não encontrado."
        texto = evento.obter_dados_basicos() + "\n" + evento.obter_detalhes() + "\n"
        texto += f"Capacidade máxima: {evento.get_capacidade_maxima()}\n"
        texto += f"Vagas disponíveis: {evento.vagas_disponiveis()}\n"
        if isinstance(evento, ApresentacaoMusical) and evento.possui_transmissao():
            texto += f"Link de transmissão: {evento.get_link_transmissao()}\n"
        return texto

    # PB12 (o participante não vê o link de transmissão aqui)
    def consultar_evento_participante(self, codigo):
        evento = self._buscar_evento(codigo)
        if evento is None:
            return f"Evento '{codigo}' não encontrado."
        if evento.get_capacidade_maxima() == 0:
            situacao = "Evento sem vagas para inscrição"
        elif evento.possui_vagas():
            situacao = f"{evento.vagas_disponiveis()} vaga(s) disponível(is)"
        else:
            situacao = "Esgotado"
        return evento.obter_dados_basicos() + "\n" + evento.obter_detalhes() + f"\nSituação: {situacao}\n"

    # ==================== participantes ====================
    # PB13 e PB14
    def cadastrar_participante(self, participante):
        if not participante.validar_dados():
            self._ultima_mensagem = ("Cadastro não realizado: preencha código, nome, e-mail e telefone, "
                                     "e informe um e-mail válido (ex.: nome@email.com).")
            return False
        if self._buscar_participante(participante.get_codigo()) is not None:
            self._ultima_mensagem = (f"Cadastro não realizado: já existe um participante com o "
                                     f"código '{participante.get_codigo()}'.")
            return False
        self._participantes.append(participante)
        self._ultima_mensagem = f"Participante '{participante.get_nome()}' cadastrado com sucesso."
        return True

    # PB36: o participante entra no sistema só com o código
    def identificar_participante(self, codigo):
        participante = self._buscar_participante(codigo)
        if participante is None:
            self._ultima_mensagem = f"Participante '{codigo}' não encontrado. Procure o administrador."
            return False
        self._ultima_mensagem = f"Bem-vindo(a), {participante.get_nome()}!"
        return True

    # Devolve o código como foi cadastrado (ex.: digitou p001, devolve P001)
    def obter_codigo_participante(self, codigo):
        participante = self._buscar_participante(codigo)
        if participante is None:
            return ""
        return participante.get_codigo()

    # PB15 / HU-A08
    def listar_participantes(self):
        if len(self._participantes) == 0:
            return "Nenhum participante cadastrado."
        texto = "=== PARTICIPANTES CADASTRADOS ===\n"
        for participante in self._participantes:
            texto += participante.obter_dados() + "\n"
        return texto

    # ==================== inscrições ====================
    # Verifica as regras sem criar a inscrição (o menu usa antes de pedir confirmação)
    def pode_se_inscrever(self, cod_participante, cod_evento):
        participante = self._buscar_participante(cod_participante)
        evento = self._buscar_evento(cod_evento)
        if participante is None:
            self._ultima_mensagem = f"Inscrição não realizada: participante '{cod_participante}' não encontrado."
            return False
        if evento is None:
            self._ultima_mensagem = f"Inscrição não realizada: evento '{cod_evento}' não encontrado."
            return False
        if evento.possui_inscricao(participante):   # PB18 / RN03
            self._ultima_mensagem = f"Inscrição não realizada: você já está inscrito(a) em '{evento.get_titulo()}'."
            return False
        if evento.get_capacidade_maxima() == 0:      # PB17 / RN02
            self._ultima_mensagem = (f"Inscrição não realizada: o evento '{evento.get_titulo()}' não tem vagas "
                                     "disponíveis (evento sem vagas para inscrição).")
            return False
        if not evento.possui_vagas():                # PB17 / RN02
            self._ultima_mensagem = (f"Inscrição não realizada: o evento '{evento.get_titulo()}' não tem vagas "
                                     "disponíveis (lotado).")
            return False
        self._ultima_mensagem = f"Há vaga disponível em '{evento.get_titulo()}'."
        return True

    # PB16 a PB20
    def realizar_inscricao(self, cod_participante, cod_evento):
        if not self.pode_se_inscrever(cod_participante, cod_evento):
            return False
        participante = self._buscar_participante(cod_participante)
        evento = self._buscar_evento(cod_evento)
        inscricao = Inscricao(self._gerar_codigo_inscricao(), participante, evento)
        self._inscricoes.append(inscricao)
        evento.adicionar_inscricao(inscricao)
        data = inscricao.get_data_inscricao().strftime("%d/%m/%Y")
        self._ultima_mensagem = (f"Inscrição {inscricao.get_codigo()} realizada em {data} "
                                 f"no evento '{evento.get_titulo()}'.")
        return True

    # PB21: inscrições do participante (ativas e canceladas)
    def consultar_inscricoes_participante(self, cod_participante):
        participante = self._buscar_participante(cod_participante)
        if participante is None:
            return f"Participante '{cod_participante}' não encontrado."
        texto = ""
        for inscricao in self._inscricoes:
            if inscricao.get_participante() == participante:
                texto += inscricao.obter_dados() + "\n"
        if texto == "":
            return "Você não possui inscrições."
        return f"=== INSCRIÇÕES DE {participante.get_nome().upper()} ===\n" + texto

    # PB23 / HU-A09: participantes com inscrição ativa em um evento
    def consultar_inscricoes_evento(self, cod_evento):
        evento = self._buscar_evento(cod_evento)
        if evento is None:
            return f"Evento '{cod_evento}' não encontrado."
        ativas = evento.obter_inscricoes_ativas()
        texto = f"=== INSCRIÇÕES DO EVENTO: {evento.get_titulo()} [{evento.get_codigo()}] ===\n"
        if len(ativas) == 0:
            texto += "Nenhuma inscrição ativa para este evento.\n"
        for inscricao in ativas:
            p = inscricao.get_participante()
            data = inscricao.get_data_inscricao().strftime("%d/%m/%Y")
            texto += (f"[{inscricao.get_codigo()}] {p.get_nome()} ({p.get_codigo()}) | "
                      f"E-mail: {p.get_email()} | Inscrito em: {data}\n")
        texto += (f"Vagas ocupadas: {len(ativas)} | Vagas disponíveis: {evento.vagas_disponiveis()} | "
                  f"Capacidade: {evento.get_capacidade_maxima()}\n")
        return texto

    # Parte comum aos dois tipos de cancelamento
    def _cancelar(self, inscricao):
        if not inscricao.cancelar():
            self._ultima_mensagem = (f"Cancelamento não realizado: a inscrição {inscricao.get_codigo()} "
                                     "já está cancelada.")
            return False
        evento = inscricao.get_evento()   # PB25 / RN04: a vaga é liberada automaticamente
        self._ultima_mensagem = (f"Inscrição {inscricao.get_codigo()} cancelada. Vagas disponíveis em "
                                 f"'{evento.get_titulo()}': {evento.vagas_disponiveis()}/"
                                 f"{evento.get_capacidade_maxima()}.")
        return True

    # PB24 / HU-A10: cancelamento pelo administrador
    def cancelar_inscricao(self, cod_inscricao):
        inscricao = self._buscar_inscricao(cod_inscricao)
        if inscricao is None:
            self._ultima_mensagem = f"Cancelamento não realizado: inscrição '{cod_inscricao}' não encontrada."
            return False
        return self._cancelar(inscricao)

    # PB22: o participante só cancela uma inscrição dele
    def cancelar_inscricao_participante(self, cod_participante, cod_inscricao):
        participante = self._buscar_participante(cod_participante)
        inscricao = self._buscar_inscricao(cod_inscricao)
        if participante is None or inscricao is None or not (inscricao.get_participante() == participante):
            self._ultima_mensagem = (f"Cancelamento não realizado: inscrição '{cod_inscricao}' não "
                                     "encontrada entre as suas inscrições.")
            return False
        return self._cancelar(inscricao)

    # PB26 / PB27 / RN05: se der certo, o link fica na mensagem
    def consultar_link_transmissao(self, cod_participante, cod_evento):
        participante = self._buscar_participante(cod_participante)
        evento = self._buscar_evento(cod_evento)
        if participante is None:
            self._ultima_mensagem = f"Participante '{cod_participante}' não encontrado."
            return False
        if evento is None:
            self._ultima_mensagem = f"Evento '{cod_evento}' não encontrado."
            return False
        if not isinstance(evento, ApresentacaoMusical):
            self._ultima_mensagem = (f"O evento '{evento.get_titulo()}' não é uma apresentação musical "
                                     "e não possui transmissão.")
            return False
        if not evento.possui_transmissao():
            self._ultima_mensagem = f"O evento '{evento.get_titulo()}' não possui transmissão on-line."
            return False
        link = evento.obter_link_transmissao(participante)
        if link is None:
            self._ultima_mensagem = (f"Link não disponível: é necessário ter inscrição ativa em "
                                     f"'{evento.get_titulo()}'.")
            return False
        self._ultima_mensagem = f"Link de transmissão de '{evento.get_titulo()}': {link}"
        return True

    # ==================== consulta externa (interface ConsultaEventos) ====================
    def consultar_dados_basicos(self, codigo_evento):
        evento = self._buscar_evento(codigo_evento)
        if evento is None:
            return f"Evento '{codigo_evento}' não encontrado."
        return evento.obter_dados_basicos()

    def consultar_vagas(self, codigo_evento):
        evento = self._buscar_evento(codigo_evento)
        if evento is None:
            return 0
        return evento.vagas_disponiveis()

    def possui_vagas(self, codigo_evento):
        evento = self._buscar_evento(codigo_evento)
        if evento is None:
            return False
        return evento.possui_vagas()
