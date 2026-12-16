# Camada de interação do participante
class MenuParticipante:

    def __init__(self, cepc):
        self._cepc = cepc
        self._codigo_participante = ""

    # PB36: o participante se identifica só pelo código, sem senha
    def identificar_participante(self):
        codigo = input("Informe seu código de participante: ").strip()
        if self._cepc.identificar_participante(codigo):
            self._codigo_participante = self._cepc.obter_codigo_participante(codigo)
            print(self._cepc.obter_mensagem())
            return True
        print("[Erro] " + self._cepc.obter_mensagem())
        return False

    def exibir_menu(self):
        print(f"\n--- MENU PARTICIPANTE ({self._codigo_participante}) ---")
        print("1. Consultar Programação")
        print("2. Ver Detalhes e Vagas de um Evento")
        print("3. Fazer Inscrição em um Evento")
        print("4. Minhas Inscrições")
        print("5. Cancelar uma Inscrição")
        print("6. Obter Link de Transmissão")
        print("0. Sair")

    def _mostrar_resultado(self, sucesso):
        if sucesso:
            print("[OK] " + self._cepc.obter_mensagem())
        else:
            print("[Erro] " + self._cepc.obter_mensagem())

    def _ler_codigo(self, campo):
        valor = input(campo + ": ").strip()
        if valor == "":
            raise ValueError(campo + " é obrigatório.")
        return valor

    def _confirmar(self, pergunta):
        resposta = input(pergunta + " (s/n): ").strip().lower()
        return resposta == "s"

    # PB16: confere as regras, mostra o evento e as vagas e só então pede confirmação
    def fazer_inscricao(self):
        codigo_evento = self._ler_codigo("Código do evento")
        if not self._cepc.pode_se_inscrever(self._codigo_participante, codigo_evento):
            print("[Erro] " + self._cepc.obter_mensagem())
            return
        print("\n" + self._cepc.consultar_evento_participante(codigo_evento))
        if not self._confirmar("Confirmar inscrição?"):
            print("Inscrição não realizada.")
            return
        self._mostrar_resultado(self._cepc.realizar_inscricao(self._codigo_participante, codigo_evento))

    # PB22
    def cancelar_inscricao(self):
        print("\n" + self._cepc.consultar_inscricoes_participante(self._codigo_participante))
        codigo = self._ler_codigo("Código da inscrição a cancelar")
        if not self._confirmar(f"Confirmar o cancelamento da inscrição {codigo}?"):
            print("Cancelamento não realizado.")
            return
        self._mostrar_resultado(self._cepc.cancelar_inscricao_participante(self._codigo_participante, codigo))

    # PB26 / PB27
    def obter_link_transmissao(self):
        codigo_evento = self._ler_codigo("Código do evento")
        self._mostrar_resultado(self._cepc.consultar_link_transmissao(self._codigo_participante, codigo_evento))

    def executar(self):
        if not self.identificar_participante():
            return
        while True:
            self.exibir_menu()
            opcao = input("Escolha uma opção: ").strip()
            try:
                if opcao == "1":
                    print("\n" + self._cepc.listar_eventos())
                elif opcao == "2":
                    codigo = self._ler_codigo("Código do evento")
                    print("\n" + self._cepc.consultar_evento_participante(codigo))
                elif opcao == "3":
                    self.fazer_inscricao()
                elif opcao == "4":
                    print("\n" + self._cepc.consultar_inscricoes_participante(self._codigo_participante))
                elif opcao == "5":
                    self.cancelar_inscricao()
                elif opcao == "6":
                    self.obter_link_transmissao()
                elif opcao == "0":
                    break
                else:
                    print("Opção inválida.")
            except ValueError as erro:
                print(f"[Erro]: {erro}")
