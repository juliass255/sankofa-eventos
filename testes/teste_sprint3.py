# Casos de teste do Sprint 3 (PB38)
# Para executar, na pasta do projeto: python -m testes.teste_sprint3
from datetime import date

from src.cepc import CEPC
from src.exposicao import Exposicao
from src.oficina import Oficina
from src.participante import Participante


def preparar():
    cepc = CEPC()
    cepc.cadastrar_evento(Oficina("OFI01", "Percussão", date(2027, 2, 15), "Ritmos", "Mestre Bira", 10, 12, 1))
    cepc.cadastrar_evento(Exposicao("EXP01", "Memórias", date(2027, 1, 10), 3, 40, 8, 0))
    cepc.cadastrar_participante(Participante("P001", "Ana", "ana@email.com", "71999990001"))
    cepc.cadastrar_participante(Participante("P002", "Bruno", "bruno@email.com", "71999990002"))
    return cepc


def teste_programacao_em_ordem_de_data():
    texto = preparar().listar_eventos()
    assert texto.index("EXP01") < texto.index("OFI01")


def teste_cadastrar_participante():
    cepc = preparar()
    assert "Ana" in cepc.listar_participantes()


def teste_codigo_de_participante_repetido():
    cepc = preparar()
    assert not cepc.cadastrar_participante(Participante("p001", "Outra", "o@email.com", "7100000000"))
    assert "já existe" in cepc.obter_mensagem()


def teste_dados_obrigatorios_e_email():
    cepc = preparar()
    assert not cepc.cadastrar_participante(Participante("P009", "", "x@email.com", "71000"))
    assert not cepc.cadastrar_participante(Participante("P009", "Zé", "email-sem-arroba", "71000"))
    assert not cepc.cadastrar_participante(Participante("P009", "Zé", "ze @email.com", "71000"))
    assert not cepc.cadastrar_participante(Participante("P009", "Zé", "ze@email", "71000"))
    assert not cepc.cadastrar_participante(Participante("P009", "Zé", "ze@email.com", ""))
    assert cepc.cadastrar_participante(Participante("P009", "Zé", "ze@email.com", "71000"))


def teste_identificar_participante():
    cepc = preparar()
    assert cepc.identificar_participante("P001")
    assert cepc.identificar_participante(" p001 ")   # ignora maiúsculas e espaços
    assert not cepc.identificar_participante("P999")


def teste_inscricao_com_vaga():
    cepc = preparar()
    assert cepc.realizar_inscricao("P001", "OFI01")
    assert "INS" in cepc.obter_mensagem()
    assert cepc.consultar_vagas("OFI01") == 0
    assert "Ana" not in cepc.listar_eventos()        # consulta não altera dados
    assert "Situação: Esgotado" in cepc.consultar_evento_participante("OFI01")


def teste_evento_lotado():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "OFI01")
    assert not cepc.realizar_inscricao("P002", "OFI01")
    assert "não tem vagas" in cepc.obter_mensagem()


def teste_capacidade_zero():
    cepc = preparar()
    assert not cepc.realizar_inscricao("P001", "EXP01")


def teste_inscricao_repetida():
    cepc = preparar()
    cepc.cadastrar_evento(Oficina("OFI02", "Dança", date(2027, 3, 1), "Samba", "Rita", 5, 4, 10))
    assert cepc.realizar_inscricao("P001", "OFI02")
    assert not cepc.realizar_inscricao("P001", "OFI02")
    assert "já está inscrito" in cepc.obter_mensagem()
    assert cepc.realizar_inscricao("P001", "OFI01")   # pode se inscrever em outro evento


def teste_codigos_de_inscricao_diferentes():
    cepc = preparar()
    cepc.cadastrar_evento(Oficina("OFI02", "Dança", date(2027, 3, 1), "Samba", "Rita", 5, 4, 10))
    cepc.realizar_inscricao("P001", "OFI02")
    codigo1 = cepc.obter_mensagem().split()[1]
    cepc.realizar_inscricao("P002", "OFI02")
    codigo2 = cepc.obter_mensagem().split()[1]
    assert codigo1 != codigo2


def teste_participante_ou_evento_inexistente():
    cepc = preparar()
    assert not cepc.realizar_inscricao("P999", "OFI01")
    assert not cepc.realizar_inscricao("P001", "XXX")


if __name__ == "__main__":
    testes = [
        teste_programacao_em_ordem_de_data,
        teste_cadastrar_participante,
        teste_codigo_de_participante_repetido,
        teste_dados_obrigatorios_e_email,
        teste_identificar_participante,
        teste_inscricao_com_vaga,
        teste_evento_lotado,
        teste_capacidade_zero,
        teste_inscricao_repetida,
        teste_codigos_de_inscricao_diferentes,
        teste_participante_ou_evento_inexistente,
    ]
    for teste in testes:
        teste()
        print("OK -", teste.__name__)
    print(f"\n{len(testes)} testes do Sprint 3 passaram.")
