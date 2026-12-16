# Executa os testes dos Sprints 2, 3 e 4.
# Uso: python main.py --testes
# Se algum teste falhar, o Python para e mostra qual foi (AssertionError).
from testes import teste_sprint2, teste_sprint3, teste_sprint4


def executar_todos():
    total = 0
    for modulo in [teste_sprint2, teste_sprint3, teste_sprint4]:
        print(f"\n--- {modulo.__name__} ---")
        for teste in modulo.TESTES:
            teste()
            print("OK   ", teste.__name__)
            total = total + 1
    print(f"\n{total}/{total} testes passaram.")
