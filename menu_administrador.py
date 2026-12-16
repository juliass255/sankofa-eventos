from datetime import datetime

from src.apresentacaomusical import ApresentacaoMusical
from src.exposicao import Exposicao
from src.oficina import Oficina
from src.participante import Participante


# Camada de interação do administrador: lê os dados, valida cada entrada
# e chama a camada de domínio (CEPC).
class MenuAdministrador:

    def __init__(self, cepc):
        self._cepc = cepc

    def exibir_menu(self):
        print("\n--- MENU ADMINISTRADOR ---")
        print("1. Cadastrar Exposição")
        print("2. Cadastrar Apresentação Musical")
        print("3. Cadastrar Oficina")
        print("4. Listar Eventos")
        print("5. Consultar Detalhes de Evento")
        print("6. Cadastrar Participante")
        print("7. Listar Participantes")
        print("8. Consultar Inscrições de um Evento")
        print("9. Cancelar Inscrição")
        print("0. Sair")

    # ---------- leitura de dados ----------
    # Se a entrada for inválida, lança ValueError com a mensagem;
    # o laço do executar() captura e mostra o erro.
    def _ler_texto(self, campo):
        valor = input(campo + ": ").strip()
        if valor == "":
            raise ValueError(campo + " é obrigatório(a).")
        return valor

    def _ler_inteiro(self, campo, opcional=False):
        if opcional:
            texto = input(campo + " (Enter para 0): ").strip()
            if texto == "":
                return 0
        else:
            texto = input(campo + ": ").strip()
        try:
            valor = int(texto)
        except ValueError:
            raise ValueError(campo + " deve ser um número inteiro.")
        if valor < 0:
            raise ValueError(campo + " não pode ser negativo(a).")
        return valor

    def _ler_data(self, campo):
        texto = self._ler_texto(campo)
        try:
            return datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            raise ValueError("Data inválida. Use DD/MM/AAAA.")

    def _confirmar(self, pergunta):
        resposta = input(pergunta + " (s/n): ").strip().lower()
        return resposta == "s"

    def _mostrar_resultado(self, sucesso):
        if sucesso:
            print("[OK] " + self._cepc.obter_mensagem())
        else:
            print("[Erro] " + self._cepc.obter_mensagem())

    # ---------- eventos ----------
    # PB05
    def cadastrar_exposicao(self):
        print("\n--- CADASTRO DE EXPOSIÇÃO ---")
        codigo = self._ler_texto("Código")
        titulo = self._ler_texto("Título")
        data = self._ler_data("Data (DD/MM/AAAA)")
        duracao = self._ler_inteiro("Duração em horas", True)
        capacidade = self._ler_inteiro("Capacidade máxima", True)
        salas = self._ler_inteiro("Quantidade de salas")
        obras = self._ler_inteiro("Quantidade de obras")
        evento = Exposicao(codigo, titulo, data, salas, obras, duracao, capacidade)
        self._mostrar_resultado(self._cepc.cadastrar_evento(evento))

    # PB06
    def cadastrar_apresentacao_musical(self):
        print("\n--- CADASTRO DE APRESENTAÇÃO MUSICAL ---")
        codigo = self._ler_texto("Código")
        titulo = self._ler_texto("Título")
        data = self._ler_data("Data (DD/MM/AAAA)")
        duracao = self._ler_inteiro("Duração em horas", True)
        capacidade = self._ler_inteiro("Capacidade máxima", True)
        estilo = self._ler_texto("Estilo musical")
        artistas = self._ler_inteiro("Quantidade de artistas")
        resposta = input("Haverá transmissão on-line? (s/n): ").strip().lower()
        if resposta == "s":
            link = self._ler_texto("Link de transmissão")
            if not (link.startswith("http://") or link.startswith("https://")) or " " in link:
                raise ValueError("Link inválido. Informe um endereço começando com http:// ou https://.")
        elif resposta == "n":
            link = None
        else:
            raise ValueError("Informe s ou n para a transmissão.")
        evento = ApresentacaoMusical(codigo, titulo, data, estilo, artistas, link, duracao, capacidade)
        self._mostrar_resultado(self._cepc.cadastrar_evento(evento))

    # PB07
    def cadastrar_oficina(self):
        print("\n--- CADASTRO DE OFICINA ---")
        codigo = self._ler_texto("Código")
        titulo = self._ler_texto("Título")
        data = self._ler_data("Data (DD/MM/AAAA)")
        duracao = self._ler_inteiro("Duração em horas", True)
        capacidade = self._ler_inteiro("Capacidade máxima", True)
        tema = self._ler_texto("Tema")
        instrutor = self._ler_texto("Instrutor responsável")
        horas = self._ler_inteiro("Horas de atividades práticas")
        evento = Oficina(codigo, titulo, data, tema, instrutor, horas, duracao, capacidade)
        self._mostrar_resultado(self._cepc.cadastrar_evento(evento))

    # ---------- participantes ----------
    # PB13 e PB14
    def cadastrar_participante(self):
        print("\n--- CADASTRO DE PARTICIPANTE ---")
        codigo = self._ler_texto("Código")
        nome = self._ler_texto("Nome")
        email = self._ler_texto("E-mail")
        telefone = self._ler_texto("Telefone")
        participante = Participante(codigo, nome, email, telefone)
        self._mostrar_resultado(self._cepc.cadastrar_participante(participante))

    # ---------- inscrições ----------
    # PB24 / HU-A10
    def cancelar_inscricao(self):
        codigo = self._ler_texto("Código da inscrição")
        if not self._confirmar(f"Confirmar o cancelamento da inscrição {codigo}?"):
            print("Cancelamento não realizado.")
            return
        self._mostrar_resultado(self._cepc.cancelar_inscricao(codigo))

    def executar(self):
        while True:
            self.exibir_menu()
            opcao = input("Escolha uma opção: ").strip()
            try:
                if opcao == "1":
                    self.cadastrar_exposicao()
                elif opcao == "2":
                    self.cadastrar_apresentacao_musical()
                elif opcao == "3":
                    self.cadastrar_oficina()
                elif opcao == "4":
                    print("\n" + self._cepc.listar_eventos())
                elif opcao == "5":
                    codigo = self._ler_texto("Código do evento")
                    print("\n" + self._cepc.consultar_evento_administrador(codigo))
                elif opcao == "6":
                    self.cadastrar_participante()
                elif opcao == "7":
                    print("\n" + self._cepc.listar_participantes())
                elif opcao == "8":
                    codigo = self._ler_texto("Código do evento")
                    print("\n" + self._cepc.consultar_inscricoes_evento(codigo))
                elif opcao == "9":
                    self.cancelar_inscricao()
                elif opcao == "0":
                    break
                else:
                    print("Opção inválida.")
            except ValueError as erro:
                print(f"[Erro]: {erro}")
