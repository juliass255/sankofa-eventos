from src.cepc import CEPC
from src.menu_administrador import MenuAdministrador
from src.menu_participante import MenuParticipante


class Aplicacao:
    def __init__(self):
        self._cepc = CEPC()

    def escolher_perfil(self) -> str:
        print("\n===== SANKOFA EVENTOS - CEPC =====")
        print("1. Administrador")
        print("2. Participante")
        print("0. Encerrar")
        return input("Escolha o perfil: ").strip()

    # PB04 e PB36: cada perfil tem seu próprio menu
    def executar(self) -> None:
        while True:
            perfil = self.escolher_perfil()
            if perfil == "1":
                MenuAdministrador().executar(self._cepc)
            elif perfil == "2":
                MenuParticipante().executar(self._cepc)
            elif perfil == "0":
                print("Aplicação encerrada.")
                break
            else:
                print("Perfil inválido.")
