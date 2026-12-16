# CEPC – Sistema de Gerenciamento de Eventos Culturais (versão final simplificada)

## Requisitos
- **Python 3.6 ou superior**. Não precisa instalar nenhuma biblioteca.
- Execute os comandos **dentro da pasta `cepc`**, onde está o `main.py`.
- No Windows, use `py` no lugar de `python`.

## Como executar

| Comando | O que faz |
| --- | --- |
| `python main.py` | Abre o sistema **com dados de demonstração** |
| `python main.py --vazio` | Abre o sistema sem dados |
| `python main.py --testes` | Roda os 38 testes automáticos |

Os dados ficam só em memória: ao encerrar, tudo é descartado.

## Arquitetura em duas camadas (como no material "Arquitetura de Software" e no estudo de caso ICDev)

| Camada | Classes | Responsabilidade |
| --- | --- | --- |
| Interação | `Aplicacao`, `MenuAdministrador`, `MenuParticipante` | Menus, leitura dos dados, validação de cada entrada, mensagens |
| Domínio | `CEPC`, `Evento` (abstrata), `Exposicao`, `ApresentacaoMusical`, `Oficina`, `Participante`, `Inscricao`, `ConsultaEventos` (interface) | Regras de negócio, validação do conjunto de dados (métodos que retornam True/False), coleções |

A camada de interação conhece o domínio, mas o domínio nunca conhece a interação: nenhuma classe de domínio usa `input()` ou `print()`.

## Estrutura

```
cepc/
├── main.py                      ponto de entrada
├── README.md
├── src/
│   ├── aplicacao.py             escolha de perfil
│   ├── menu_administrador.py    interação do administrador
│   ├── menu_participante.py     interação do participante
│   ├── cepc.py                  controlador do domínio (eventos, participantes, inscrições)
│   ├── consulta_eventos.py      interface de consulta externa (classe abstrata só com métodos abstratos)
│   ├── evento.py                classe abstrata Evento
│   ├── exposicao.py / apresentacaomusical.py / oficina.py
│   ├── participante.py
│   ├── inscricao.py
│   └── dados_demonstracao.py    dados de exemplo
└── testes/
    ├── executar_testes.py
    └── teste_sprint2.py / teste_sprint3.py / teste_sprint4.py
```

## Conceitos de POO usados e onde estão no material

| Conceito | Onde aparece no código | Material |
| --- | --- | --- |
| Classes, `__init__`, `self`, atributos | Todas as classes | Classes em Python |
| Encapsulamento: atributos com `_` e getters `get_...()` | `Evento`, `Participante`, `Inscricao`... | Encapsulamento em Python |
| Herança e `super().__init__()` | `Exposicao`, `ApresentacaoMusical` e `Oficina` herdam de `Evento` | Composição/Herança Python |
| Sobreposição e reaproveitamento com `super()` | `validar_dados()` das subclasses chama `super().validar_dados()` | Composição/Herança Python |
| Classe abstrata (`ABC`, `@abstractmethod`) | `Evento`: `obter_categoria()`, `obter_detalhes()`, `calcular_custo()` | Classes Abstratas |
| Interface (contrato) | `ConsultaEventos`, implementada por `CEPC` | Interfaces |
| Polimorfismo | `listar_eventos()` chama `obter_dados_basicos()` e `obter_detalhes()` sem saber o tipo do evento | Polimorfismo |
| `isinstance` | `CEPC` confere se o evento é `ApresentacaoMusical` antes de buscar o link | Casting e instanceof |
| Agregação (listas de objetos) | `CEPC` guarda eventos, participantes e inscrições; `Evento` guarda suas inscrições | Composição |
| Campos estáticos | `Inscricao.ATIVA` e `Inscricao.CANCELADA` | Campos e Métodos Estáticos |
| `__eq__` e `__str__` | `Evento` e `Participante` são iguais quando têm o mesmo código (RN01) | Herança (classe object) |
| Tratamento de exceção (`try/except`, `raise`) | Só na camada de interação: número ou data digitados errados | Tratamento de Exceção |
| Validações que retornam True/False | `validar_dados()` em todas as classes de domínio | Estudo de caso ICDev |

## O que foi simplificado em relação à versão anterior

| Antes | Agora | Motivo |
| --- | --- | --- |
| Anotações de tipo (`-> str`, `list[Evento]`, `str \| None`) | Removidas | Não aparecem no material; o Python não exige |
| `@property` com setters | Getters simples `get_codigo()`, `get_titulo()`... | Forma básica de encapsulamento do material |
| Atributos com `__` (dois sublinhados) | Um sublinhado `_` | Convenção usada nos exemplos do material |
| `@staticmethod` | Métodos normais | Mais simples; não era necessário |
| `Enum StatusInscricao` | Campos estáticos `Inscricao.ATIVA` e `Inscricao.CANCELADA` | Enum não faz parte do material (o ICDev deixa como "evolução futura") |
| Interface `TransmissivelOnline` com herança múltipla | Removida; `ApresentacaoMusical` tem o método `obter_link_transmissao(participante)` | O material diz: "Não vamos abordar herança múltipla nesta disciplina" |
| `__hash__`, `__lt__` e `sorted()` | O `CEPC` insere cada evento na posição certa da lista (laço `for`) | Usa só estruturas de repetição |
| Construtores lançando `ValueError` | Validação com `validar_dados()` retornando True/False | Igual ao estudo de caso ICDev (camada de domínio sem exceções) |
| List comprehension, `any`, `sum`, `if/else` em uma linha | Laços `for` e `if/else` comuns | Estruturas básicas do material |
| Teste que simulava o teclado (`builtins`, `io`, `contextlib`) | Removido; o fluxo pelos menus é verificado pelo roteiro manual | Técnica avançada |
| `traceback`, `getattr`, `dir` no executor de testes | Laço simples sobre a lista `TESTES` de cada arquivo | Mais simples |

**O comportamento do sistema não mudou.** A saída do programa ficou idêntica à da versão anterior em todo o roteiro manual e no teste do zero.

**Opcional, para seguir à risca o UML da professora:** se quiserem a interface `ITransmissivelOnline`, basta criar a classe abstrata com o método `obter_link_transmissao(participante)` e declarar `class ApresentacaoMusical(Evento, TransmissivelOnline)`. Isso é herança múltipla, que o material deixa fora da disciplina, e por isso ficou de fora.
