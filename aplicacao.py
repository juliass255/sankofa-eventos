from src.menu_administrador import MenuAdministrador
from src.menu_participante import MenuParticipante


# Escolha de perfil (PB04 e PB36): cada perfil tem o seu menu
class Aplicacao:

    def __init__(self, cepc):
        self._cepc = cepc

    def escolher_perfil(self):
        print("\n===== SANKOFA EVENTOS - CEPC =====")
        print("1. Administrador")
        print("2. Participante")
        print("0. Encerrar")
        return input("Escolha o perfil: ").strip()

    def executar(self):
        while True:
            perfil = self.escolher_perfil()
            if perfil == "1":
                menu = MenuAdministrador(self._cepc)
                menu.executar()
            elif perfil == "2":
                menu = MenuParticipante(self._cepc)
                menu.executar()
            elif perfil == "0":
                print("Aplicação encerrada.")
                break
            else:
                print("Perfil inválido.")
