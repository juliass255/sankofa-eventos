# Casos de teste do Sprint 2 (regressão: precisam continuar passando nos próximos sprints)
# Para executar, na pasta do projeto: python -m testes.teste_sprint2
from datetime import date

from src.apresentacaomusical import ApresentacaoMusical
from src.cepc import CEPC
from src.exposicao import Exposicao
from src.oficina import Oficina


def teste_cadastrar_as_tres_categorias():
    cepc = CEPC()
    assert cepc.cadastrar_evento(Exposicao("EXP01", "Memórias", date(2027, 3, 10), 3, 40))
    assert cepc.cadastrar_evento(ApresentacaoMusical("MUS01", "Samba", date(2027, 2, 20), "Samba", 6))
    assert cepc.cadastrar_evento(Oficina("OFI01", "Percussão", date(2027, 2, 15), "Ritmos", "Bira", 10))
    texto = cepc.listar_eventos()
    assert "Exposição" in texto and "Apresentação Musical" in texto and "Oficina" in texto


def teste_duracao_e_capacidade_comecam_em_zero():
    evento = Exposicao("EXP01", "Memórias", date(2027, 3, 10), 3, 40)
    assert evento.duracao == 0
    assert evento.capacidade_maxima == 0


def teste_codigo_de_evento_repetido():
    cepc = CEPC()
    cepc.cadastrar_evento(Exposicao("EXP01", "Memórias", date(2027, 3, 10), 3, 40))
    assert not cepc.cadastrar_evento(Oficina("exp01", "Outro", date(2027, 2, 15), "Ritmos", "Bira", 10))
    assert "já existe" in cepc.obter_mensagem()


def teste_campos_obrigatorios_e_valores_negativos():
    cepc = CEPC()
    assert not cepc.cadastrar_evento(Exposicao("EXP02", "Teste", date(2027, 3, 10), -1, 40))
    assert not cepc.cadastrar_evento(Oficina("OFI02", "Teste", date(2027, 3, 10), "", "Bira", 10))
    assert not cepc.cadastrar_evento(ApresentacaoMusical("MUS02", "Teste", date(2027, 3, 10), "", 6))
    erro = False
    try:
        Exposicao("", "Sem código", date(2027, 3, 10), 1, 1)
    except ValueError:
        erro = True
    assert erro
    erro = False
    try:
        Exposicao("EXP03", "Capacidade negativa", date(2027, 3, 10), 1, 1, 0, -5)
    except ValueError:
        erro = True
    assert erro


def teste_transmissao():
    com_link = ApresentacaoMusical("MUS01", "Samba", date(2027, 2, 20), "Samba", 6, "https://cepc.ba/live")
    sem_link = ApresentacaoMusical("MUS02", "Afoxé", date(2027, 2, 27), "Afoxé", 12)
    assert com_link.possui_transmissao()
    assert not sem_link.possui_transmissao()
    assert sem_link.obter_link_transmissao() is None


def teste_lista_vazia():
    assert CEPC().listar_eventos() == "Nenhum evento cultural cadastrado."


def teste_detalhes_do_evento():
    cepc = CEPC()
    cepc.cadastrar_evento(ApresentacaoMusical("MUS01", "Samba", date(2027, 2, 20), "Samba", 6,
                                              "https://cepc.ba/live", 3, 50))
    texto_admin = cepc.consultar_evento_administrador("mus01")
    assert "Vagas disponíveis: 50" in texto_admin
    assert "https://cepc.ba/live" in texto_admin
    texto_participante = cepc.consultar_evento_participante("MUS01")
    assert "50 vaga(s) disponível(is)" in texto_participante
    assert "https://cepc.ba/live" not in texto_participante   # link não aparece para o participante
    assert "não encontrado" in cepc.consultar_evento_administrador("XXX")


def teste_igualdade_de_eventos():
    a = Exposicao("EXP01", "Memórias", date(2027, 3, 10), 3, 40)
    b = Oficina("exp01", "Outro", date(2027, 2, 15), "Ritmos", "Bira", 10)
    c = Exposicao("EXP02", "Memórias", date(2027, 3, 10), 3, 40)
    assert a == b
    assert a != c


if __name__ == "__main__":
    testes = [
        teste_cadastrar_as_tres_categorias,
        teste_duracao_e_capacidade_comecam_em_zero,
        teste_codigo_de_evento_repetido,
        teste_campos_obrigatorios_e_valores_negativos,
        teste_transmissao,
        teste_lista_vazia,
        teste_detalhes_do_evento,
        teste_igualdade_de_eventos,
    ]
    for teste in testes:
        teste()
        print("OK -", teste.__name__)
    print(f"\n{len(testes)} testes do Sprint 2 passaram.")
