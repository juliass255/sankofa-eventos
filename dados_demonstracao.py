from datetime import date

from src.apresentacaomusical import ApresentacaoMusical
from src.exposicao import Exposicao
from src.oficina import Oficina
from src.participante import Participante


# Cadastra dados de exemplo usando os métodos do CEPC
# (assim as regras de negócio valem também aqui).
#
# Situação depois da carga:
#   EXP02 (10/01/2027) capacidade 0       -> evento sem vagas para inscrição
#   OFI01 (15/02/2027) capacidade 1       -> lotado (Bruno, INS002)
#   MUS01 (20/02/2027) com transmissão    -> Ana ativa (INS001); Carla cancelada (INS003)
#   MUS02 (27/02/2027) sem transmissão
#   EXP01 (10/03/2027) capacidade 30
def carregar_dados_demonstracao(cepc):
    cepc.cadastrar_evento(Exposicao("EXP01", "Memórias da Bahia", date(2027, 3, 10), 3, 40, 8, 30))
    cepc.cadastrar_evento(ApresentacaoMusical("MUS01", "Noite do Samba", date(2027, 2, 20), "Samba", 6,
                                              "https://cepc.ba/ao-vivo/mus01", 3, 50))
    cepc.cadastrar_evento(ApresentacaoMusical("MUS02", "Afoxé na Praça", date(2027, 2, 27), "Afoxé", 12,
                                              None, 2, 20))
    cepc.cadastrar_evento(Oficina("OFI01", "Oficina de Percussão", date(2027, 2, 15), "Ritmos afro-baianos",
                                  "Mestre Bira", 10, 12, 1))
    cepc.cadastrar_evento(Exposicao("EXP02", "Acervo em Restauração", date(2027, 1, 10), 1, 15, 4, 0))

    cepc.cadastrar_participante(Participante("P001", "Ana Souza", "ana@email.com", "71999990001"))
    cepc.cadastrar_participante(Participante("P002", "Bruno Lima", "bruno@email.com", "71999990002"))
    cepc.cadastrar_participante(Participante("P003", "Carla Dias", "carla@email.com", "71999990003"))

    cepc.realizar_inscricao("P001", "MUS01")   # INS001
    cepc.realizar_inscricao("P002", "OFI01")   # INS002 (a oficina fica lotada)
    cepc.realizar_inscricao("P003", "MUS01")   # INS003
    cepc.cancelar_inscricao("INS003")          # Carla: inscrição cancelada
