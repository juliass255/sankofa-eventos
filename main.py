# Ponto de entrada do sistema CEPC
#
#   python main.py            -> abre o sistema com dados de demonstração
#   python main.py --vazio    -> abre o sistema sem dados
#   python main.py --testes   -> executa todos os testes automáticos
import sys

from src.aplicacao import Aplicacao
from src.cepc import CEPC
from src.dados_demonstracao import carregar_dados_demonstracao
from testes.executar_testes import executar_todos


def main():
    opcao = ""
    if len(sys.argv) > 1:
        opcao = sys.argv[1]

    if opcao == "--testes":
        executar_todos()
        return

    cepc = CEPC()
    if opcao != "--vazio":
        carregar_dados_demonstracao(cepc)
        print("Dados de demonstração carregados (participantes: P001, P002, P003).")

    aplicacao = Aplicacao(cepc)
    aplicacao.executar()


main()
