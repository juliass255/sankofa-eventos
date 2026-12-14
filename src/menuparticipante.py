class MenuParticipante:
    def __init__(self):
        self._cepc = None
        self._codigo_participante = ""

    # PB36: o participante se identifica só pelo código, sem senha
    def identificar_participante(self) -> bool:
        codigo = input("Informe seu código de participante: ").strip()
        if self._cepc.identificar_participante(codigo):
            self._codigo_participante = codigo
            print(self._cepc.obter_mensagem())
            return True
        print("[Erro] " + self._cepc.obter_mensagem())
        return False

    def exibir_menu(self) -> None:
        print(f"\n--- MENU PARTICIPANTE ({self._codigo_participante}) ---")
        print("1. Consultar Programação")
        print("2. Ver Detalhes e Vagas de um Evento")
        print("3. Fazer Inscrição em um Evento")
        print("0. Sair")

    def _mostrar_resultado(self, sucesso: bool) -> None:
        if sucesso:
            print("[OK] " + self._cepc.obter_mensagem())
        else:
            print("[Erro] " + self._cepc.obter_mensagem())

    # PB16: mostra as vagas antes de confirmar a inscrição
    def fazer_inscricao(self) -> None:
        codigo_evento = input("Código do evento: ").strip()
        print("\n" + self._cepc.consultar_evento_participante(codigo_evento))
        if not self._cepc.possui_vagas(codigo_evento):
            print("[Erro] Inscrição não realizada: evento não encontrado ou sem vagas disponíveis.")
            return
        resposta = input("Confirmar inscrição? (s/n): ").strip().lower()
        if resposta != "s":
            print("Inscrição não realizada.")
            return
        self._mostrar_resultado(self._cepc.realizar_inscricao(self._codigo_participante, codigo_evento))

    def executar(self, cepc) -> None:
        self._cepc = cepc
        if not self.identificar_participante():
            return
        while True:
            self.exibir_menu()
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "1":
                print("\n" + self._cepc.listar_eventos())
            elif opcao == "2":
                codigo = input("Código do evento: ")
                print("\n" + self._cepc.consultar_evento_participante(codigo))
            elif opcao == "3":
                self.fazer_inscricao()
            elif opcao == "0":
                break
            else:
                print("Opção inválida.")
