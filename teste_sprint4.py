# Casos de teste do Sprint 4 (PB21 a PB27) e dos dados de demonstração
from datetime import date

from src.apresentacaomusical import ApresentacaoMusical
from src.cepc import CEPC
from src.dados_demonstracao import carregar_dados_demonstracao
from src.exposicao import Exposicao
from src.oficina import Oficina
from src.participante import Participante


def preparar():
    cepc = CEPC()
    cepc.cadastrar_evento(Oficina("OFI01", "Percussão", date(2027, 2, 15), "Ritmos", "Mestre Bira", 10, 12, 1))
    cepc.cadastrar_evento(Oficina("OFI02", "Dança", date(2027, 3, 1), "Samba", "Rita", 5, 4, 10))
    cepc.cadastrar_evento(ApresentacaoMusical("MUS01", "Samba", date(2027, 2, 20), "Samba", 6,
                                              "https://cepc.ba/live", 3, 50))
    cepc.cadastrar_evento(ApresentacaoMusical("MUS02", "Afoxé", date(2027, 2, 27), "Afoxé", 12, None, 2, 20))
    cepc.cadastrar_participante(Participante("P001", "Ana", "ana@email.com", "71999990001"))
    cepc.cadastrar_participante(Participante("P002", "Bruno", "bruno@email.com", "71999990002"))
    cepc.cadastrar_participante(Participante("P003", "Carla", "carla@email.com", "71999990003"))
    return cepc


# ---------- PB21: consultar minhas inscrições ----------
def teste_minhas_inscricoes_mostra_ativas_e_canceladas():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "MUS01")   # INS001
    cepc.realizar_inscricao("P001", "OFI02")   # INS002
    cepc.cancelar_inscricao("INS002")
    cepc.realizar_inscricao("P002", "OFI01")   # INS003 (de outro participante)
    texto = cepc.consultar_inscricoes_participante("P001")
    assert "INS001" in texto and "Status: Ativa" in texto
    assert "INS002" in texto and "Status: Cancelada" in texto
    assert "INS003" not in texto


def teste_participante_sem_inscricoes():
    assert "não possui inscrições" in preparar().consultar_inscricoes_participante("P001")


# ---------- PB22 / PB25: cancelar inscrição própria ----------
def teste_participante_cancela_inscricao_propria_e_libera_vaga():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "OFI02")
    assert cepc.consultar_vagas("OFI02") == 9
    assert cepc.cancelar_inscricao_participante("P001", "ins001")
    assert cepc.consultar_vagas("OFI02") == 10
    assert "cancelada" in cepc.obter_mensagem()


def teste_participante_nao_cancela_inscricao_de_outro():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "OFI02")
    assert not cepc.cancelar_inscricao_participante("P002", "INS001")
    assert "não encontrada entre as suas inscrições" in cepc.obter_mensagem()
    assert cepc.consultar_vagas("OFI02") == 9


def teste_cancelar_inscricao_ja_cancelada_ou_inexistente():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "OFI02")
    assert cepc.cancelar_inscricao("INS001")
    assert not cepc.cancelar_inscricao("INS001")
    assert "já está cancelada" in cepc.obter_mensagem()
    assert not cepc.cancelar_inscricao_participante("P001", "INS001")
    assert not cepc.cancelar_inscricao("INS999")
    assert "não encontrada" in cepc.obter_mensagem()


# ---------- PB23 / HU-A09: inscrições de um evento ----------
def teste_admin_consulta_inscricoes_do_evento():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "OFI02")
    cepc.realizar_inscricao("P002", "OFI02")
    cepc.realizar_inscricao("P003", "OFI02")
    cepc.cancelar_inscricao("INS002")
    texto = cepc.consultar_inscricoes_evento("ofi02")
    assert "Dança" in texto
    assert "Ana" in texto and "Carla" in texto and "Bruno" not in texto
    assert "Vagas ocupadas: 2 | Vagas disponíveis: 8 | Capacidade: 10" in texto


def teste_admin_evento_sem_inscricoes_ou_inexistente():
    cepc = preparar()
    assert "Nenhuma inscrição ativa" in cepc.consultar_inscricoes_evento("MUS02")
    assert "não encontrado" in cepc.consultar_inscricoes_evento("XXX")


# ---------- PB24 / HU-A10: cancelamento pelo administrador ----------
def teste_admin_cancela_por_codigo_e_registro_e_mantido():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "MUS01")
    assert cepc.cancelar_inscricao("ins001")                 # ignora maiúsculas/minúsculas
    assert "Status: Cancelada" in cepc.consultar_inscricoes_participante("P001")   # não foi apagada
    assert "Nenhuma inscrição ativa" in cepc.consultar_inscricoes_evento("MUS01")


def teste_evento_lotado_libera_vaga_apos_cancelamento():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "OFI01")                 # capacidade 1
    assert not cepc.realizar_inscricao("P002", "OFI01")
    cepc.cancelar_inscricao("INS001")                        # RN04
    assert cepc.consultar_vagas("OFI01") == 1
    assert cepc.realizar_inscricao("P002", "OFI01")


def teste_reinscricao_apos_cancelamento():
    # RN03: a restrição vale para inscrição ATIVA
    cepc = preparar()
    cepc.realizar_inscricao("P001", "MUS01")
    cepc.cancelar_inscricao("INS001")
    assert cepc.realizar_inscricao("P001", "MUS01")
    assert "INS002" in cepc.obter_mensagem()


def teste_ja_inscrito_tem_prioridade_sobre_lotado():
    cepc = preparar()
    cepc.realizar_inscricao("P001", "OFI01")                 # lota a oficina
    assert not cepc.realizar_inscricao("P001", "OFI01")
    assert "já está inscrito" in cepc.obter_mensagem()


# ---------- PB26 / PB27: link de transmissão ----------
def teste_link_transmissao():
    cepc = preparar()
    assert not cepc.consultar_link_transmissao("P001", "MUS01")      # sem inscrição
    assert "inscrição ativa" in cepc.obter_mensagem()
    cepc.realizar_inscricao("P001", "MUS01")
    assert cepc.consultar_link_transmissao("P001", "MUS01")          # inscrito ativo
    assert "https://cepc.ba/live" in cepc.obter_mensagem()
    cepc.cancelar_inscricao("INS001")
    assert not cepc.consultar_link_transmissao("P001", "MUS01")      # cancelada (RN08)
    cepc.realizar_inscricao("P001", "MUS02")
    assert not cepc.consultar_link_transmissao("P001", "MUS02")      # sem transmissão
    assert "não possui transmissão" in cepc.obter_mensagem()
    assert not cepc.consultar_link_transmissao("P001", "OFI02")      # não é apresentação musical
    assert "não é uma apresentação musical" in cepc.obter_mensagem()
    assert not cepc.consultar_link_transmissao("P001", "XXX")


def teste_link_direto_no_objeto():
    cepc = CEPC()
    show = ApresentacaoMusical("MUS01", "Samba", date(2027, 2, 20), "Samba", 6, "https://cepc.ba/live", 3, 50)
    ana = Participante("P001", "Ana", "ana@email.com", "7100")
    bruno = Participante("P002", "Bruno", "bruno@email.com", "7101")
    cepc.cadastrar_evento(show)
    cepc.cadastrar_participante(ana)
    cepc.cadastrar_participante(bruno)
    cepc.realizar_inscricao("P001", "MUS01")
    assert show.obter_link_transmissao(ana) == "https://cepc.ba/live"
    assert show.obter_link_transmissao(bruno) is None


def teste_link_invalido_e_recusado():
    cepc = CEPC()
    assert not cepc.cadastrar_evento(ApresentacaoMusical("M1", "T", date(2027, 1, 1), "Jazz", 2, "www.semhttp.com"))
    assert not cepc.cadastrar_evento(ApresentacaoMusical("M2", "T", date(2027, 1, 1), "Jazz", 2, ""))
    assert cepc.cadastrar_evento(ApresentacaoMusical("M3", "T", date(2027, 1, 1), "Jazz", 2, "http://x.com/live"))


# ---------- código de inscrição (PB19) ----------
def teste_codigos_comecam_em_ins001_em_cada_cepc():
    a = preparar()
    a.realizar_inscricao("P001", "OFI02")
    b = preparar()
    b.realizar_inscricao("P001", "OFI02")
    assert "INS001" in b.obter_mensagem()


# ---------- validação no domínio (RN09) ----------
def teste_valores_invalidos_no_modelo():
    cepc = CEPC()
    assert not cepc.cadastrar_evento(Exposicao("E1", "T", date(2027, 1, 1), 1, 1, 0, -1))
    assert not cepc.cadastrar_evento(Exposicao("E2", "T", date(2027, 1, 1), 1, 1, 0, "10"))
    assert not cepc.cadastrar_evento(Exposicao("E3", "T", date(2027, 1, 1), 1, 1, 0, 2.5))
    assert not cepc.cadastrar_evento(Exposicao("E4", "T", "10/01/2027", 1, 1))   # data não é date
    assert not Participante("P1", "N", "a@b..com", "1").validar_dados()


# ---------- ordem da programação (HU-A05) ----------
def teste_programacao_em_ordem_mesmo_cadastrando_fora_de_ordem():
    cepc = CEPC()
    cepc.cadastrar_evento(Exposicao("C", "Terceiro", date(2027, 3, 1), 1, 1))
    cepc.cadastrar_evento(Exposicao("A", "Primeiro", date(2027, 1, 1), 1, 1))
    cepc.cadastrar_evento(Exposicao("B", "Segundo", date(2027, 2, 1), 1, 1))
    texto = cepc.listar_eventos()
    assert texto.index("Primeiro") < texto.index("Segundo") < texto.index("Terceiro")


# ---------- consulta externa (interface ConsultaEventos) ----------
def teste_consulta_externa():
    cepc = preparar()
    assert "[OFI01]" in cepc.consultar_dados_basicos("OFI01")
    assert cepc.consultar_vagas("OFI01") == 1 and cepc.possui_vagas("OFI01")
    cepc.realizar_inscricao("P001", "OFI01")
    assert cepc.consultar_vagas("OFI01") == 0 and not cepc.possui_vagas("OFI01")


# ---------- dados de demonstração usados pelo main.py ----------
def teste_dados_demonstracao():
    cepc = CEPC()
    carregar_dados_demonstracao(cepc)
    lista = cepc.listar_eventos()
    assert lista.index("EXP02") < lista.index("OFI01") < lista.index("MUS01") < lista.index("MUS02") < lista.index("EXP01")
    assert cepc.consultar_vagas("OFI01") == 0                       # lotada
    assert cepc.consultar_vagas("MUS01") == 49                      # Ana ativa, Carla cancelada
    assert cepc.consultar_link_transmissao("P001", "MUS01")
    assert not cepc.consultar_link_transmissao("P003", "MUS01")
    assert "Cancelada" in cepc.consultar_inscricoes_participante("P003")


TESTES = [
    teste_minhas_inscricoes_mostra_ativas_e_canceladas,
    teste_participante_sem_inscricoes,
    teste_participante_cancela_inscricao_propria_e_libera_vaga,
    teste_participante_nao_cancela_inscricao_de_outro,
    teste_cancelar_inscricao_ja_cancelada_ou_inexistente,
    teste_admin_consulta_inscricoes_do_evento,
    teste_admin_evento_sem_inscricoes_ou_inexistente,
    teste_admin_cancela_por_codigo_e_registro_e_mantido,
    teste_evento_lotado_libera_vaga_apos_cancelamento,
    teste_reinscricao_apos_cancelamento,
    teste_ja_inscrito_tem_prioridade_sobre_lotado,
    teste_link_transmissao,
    teste_link_direto_no_objeto,
    teste_link_invalido_e_recusado,
    teste_codigos_comecam_em_ins001_em_cada_cepc,
    teste_valores_invalidos_no_modelo,
    teste_programacao_em_ordem_mesmo_cadastrando_fora_de_ordem,
    teste_consulta_externa,
    teste_dados_demonstracao,
]

if __name__ == "__main__":
    for teste in TESTES:
        teste()
        print("OK -", teste.__name__)
    print(f"\n{len(TESTES)} testes do Sprint 4 passaram.")
