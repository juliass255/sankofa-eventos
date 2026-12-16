# Sankofa Eventos - Sistema de Gestão Cultural (CEPC)

> *"Se wo were fi na wosankofa a yenkyi"* — Não é tabu voltar atrás e buscar o que esqueceu.

O **Sankofa Eventos** é uma aplicação desenvolvida em **Python** para o gerenciamento de programação cultural, participantes e inscrições do Centro de Eventos e Produção Cultural (**CEPC**), construída sob os paradigmas da **Programação Orientada a Objetos (POO)** e organizada com **Scrum** para a disciplina **MATA55 – Programação Orientada a Objetos (UFBA)**, sob orientação da **Profa. Rita Suzana P. Maciel**[cite: 11, 12, 14].

Inspirado no ideograma *Sankofa* da tradição Akan (África Ocidental) e na efervescência artística da Bahia, o sistema une a preservação da memória cultural à engenharia de software moderna para organizar exposições, apresentações musicais e oficinas[cite: 11, 12].

---

## Principais Funcionalidades

* **Gestão de Programação Cultural (Administrador):** Cadastro e consulta de eventos nas categorias *Exposição*, *Apresentação Musical* (presencial ou com transmissão on-line) e *Oficina*, acompanhamento de vagas, gestão de inscritos e estimativa de custos de produção[cite: 12, 14].
* **Experiência do Público (Participante):** Consulta da programação cultural, verificação de disponibilidade de vagas, realização e cancelamento de inscrições próprias e acesso a links de transmissão para inscritos ativos[cite: 12, 14].
* **Integração Externa:** Interface dedicada (`ConsultaEventos`) para consulta externa somente de leitura sobre dados básicos e disponibilidade de vagas[cite: 12, 15].

---

## Tecnologias e Metodologia

* **Linguagem:** Python 3.11+ (POO, classes abstratas com `abc.ABC`, herança, polimorfismo, enumerações com `Enum` e tratamento de exceções)[cite: 13].
* **Modelagem:** UML (Diagramas de Classes e Diagramas de Sequência)[cite: 13, 14].
* **Gestão Ágil:** Scrum (Sprints incrementais com Product Backlog priorizado, quadro Kanban e Definição de Pronto)[cite: 13, 14].

---

## Equipe e Papéis Scrum

* **Product Owner (PO):** Diogo *(responsável pela priorização do Product Backlog, refinamento das histórias de usuário e validação dos critérios de aceitação)*[cite: 14, 15].
* **Scrum Master & Arquiteta de Software:** Júlia Borges *(responsável pela condução das cerimônias Scrum, remoção de impedimentos, acompanhamento do Trello e liderança da modelagem arquitetural UML)*[cite: 11, 14].
* **Desenvolvedores:**
  * Davi *(implementação das entidades de domínio, regras de negócio e testes)*
  * João *(implementação das interfaces de terminal, fluxos de controle e testes)*

---

## Especificação do Ambiente Colaborativo (PB01)

* **Repositório e Controle de Versão:** Git e GitHub (`https://github.com/juliass255/sankofa-eventos`)[cite: 13, 14].
  * **Estratégia de Branches:**
    * `main`: branch principal e estável, atualizada apenas com incrementos validados ao final de cada Sprint[cite: 14].
    * `develop`: branch de integração contínua do Sprint em andamento.
    * `feature/pbXX-descricao` ou `docs/descricao`: branches criadas a partir da `develop` para cada tarefa do Sprint[cite: 11].
  * **Fluxo de Integração:** Toda alteração é submetida via **Pull Request (PR)** e revisada por outro integrante da equipe antes do *merge*[cite: 11, 14].
* **Gestão de Tarefas e Acompanhamento:** Quadro Kanban no **Trello** *https://trello.com/b/c8dXLcZY/%F0%9F%92%BB-cepc-desenvolvimento-scrum* organizado nas colunas: `Sprint 1 - Concluído`, `Sprint 2 - A Fazer (Em Execução)`, `Sprint 3 - Planejado (Próximo Sprint)`, `Em Andamento / Revisão de Código` e `Concluído (Sprint Atual)`[cite: 10, 14].
* **Comunicação e Cadência:** Sprints de 2 semanas com reuniões de planejamento, acompanhamento semanal e revisão/retrospectiva ao final de cada ciclo, apoiadas por comunicação assíncrona via WhatsApp/Discord[cite: 14].
* **Definição de Pronto (DoD):** Um item do backlog só é considerado concluído quando[cite: 14]:
  1. Todos os critérios de aceitação da história/PB são atendidos[cite: 14];
  2. O código está implementado e integrado ao repositório compartilhado via Pull Request[cite: 14];
  3. Os casos de teste foram executados e a funcionalidade foi demonstrada à equipe[cite: 14];
  4. As funcionalidades entregues nos Sprints anteriores continuam funcionando sem regressão[cite: 14].

---

## Modelagem Arquitetural e UML (PB02)

A solução foi projetada em três camadas para garantir baixo acoplamento, encapsulamento e aderência aos princípios de Orientação a Objetos:

1. **Camada de Apresentação:** `Aplicacao`, `MenuAdministrador` e `MenuParticipante` (interação via terminal e roteamento por perfil, identificando o participante apenas pelo código, sem senha)[cite: 14].
2. **Camada de Controle e Contratos:** `CEPC` (controladora central que gerencia as coleções em memória e aplica as regras de negócio) e a interface `ConsultaEventos` (contrato externo somente de leitura)[cite: 14, 15].
3. **Camada de Domínio:**
   * Classe abstrata `Evento` e suas especializações (`Exposicao`, `ApresentacaoMusical` e `Oficina`), utilizando herança e polimorfismo para o cálculo de custos (`calcular_custo()`) e exibição de detalhes (`obter_detalhes()`)[cite: 14].
   * Entidades `Participante` e `Inscricao`, associadas à enumeração `StatusInscricao` (`ATIVA` e `CANCELADA`).

*(Os diagramas UML de Classes Consolidado v3 e os Diagramas de Sequência dos perfis Administrador e Participante estão disponíveis na pasta `/docs/uml/` deste repositório.)*

---

## Product Backlog Revisado e Priorizado (PB03)

O Product Backlog foi revisado pela equipe e distribuído em **6 Sprints** incrementais[cite: 14, 15]:

| ID | Item do Product Backlog | Perfil / Ator | Prioridade | Sprint Planejado | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PB01** | Especificar ferramentas e procedimentos do ambiente colaborativo | Equipe | Alta | Sprint 1 | Concluído |
| **PB02** | Elaborar o diagrama UML inicial e fluxos de casos de uso | Equipe | Alta | Sprint 1 | Concluído |
| **PB03** | Organizar e priorizar o Product Backlog e definir objetivo dos incrementos | Equipe | Alta | Sprint 1 | Concluído |
| **PB04** | Disponibilizar aplicação inicial executável em Python com acessos por perfil | Equipe | Alta | Sprint 2 | Planejado |
| **PB05** | Cadastrar eventos de exposição (`Exposicao`) | Administrador | Alta | Sprint 2 | Planejado |
| **PB06** | Cadastrar apresentações musicais (`ApresentacaoMusical`), com ou sem transmissão | Administrador | Alta | Sprint 2 | Planejado |
| **PB07** | Cadastrar oficinas (`Oficina`) | Administrador | Alta | Sprint 2 | Planejado |
| **PB08** | Impedir cadastro de eventos com código duplicado ou valores negativos | Regra | Alta | Sprint 2 | Planejado |
| **PB09** | Consultar a lista de eventos cadastrados | Administrador | Alta | Sprint 2 | Planejado |
| **PB10** | Consultar detalhes completos de um evento específico | Administrador | Alta | Sprint 2 | Planejado |
| **PB11** | Consultar a programação de eventos disponíveis | Participante | Média | Sprint 2 | Planejado |
| **PB12** | Consultar detalhes públicos de um evento específico | Participante | Média | Sprint 2 | Planejado |
| **PB13** | Cadastrar participantes (`Participante`) | Administrador | Alta | Sprint 3 | Planejado |
| **PB14** | Impedir cadastro de participante com código duplicado ou dados vazios | Regra | Alta | Sprint 3 | Planejado |
| **PB15** | Consultar a lista de participantes cadastrados | Administrador | Média | Sprint 3 | Planejado |
| **PB16** | Realizar inscrição em um evento (`Inscricao`) | Participante | Alta | Sprint 3 | Planejado |
| **PB17** | Impedir inscrição em evento com capacidade máxima esgotada | Regra | Alta | Sprint 3 | Planejado |
| **PB18** | Impedir que participante possua mais de uma inscrição ativa no mesmo evento | Regra | Alta | Sprint 3 | Planejado |
| **PB19** | Permitir que um mesmo participante se inscreva em diferentes eventos | Regra | Alta | Sprint 3 | Planejado |
| **PB20** | Vincular inscrição automaticamente ao participante identificado | Regra | Alta | Sprint 3 | Planejado |
| **PB21** | Consultar inscrições vinculadas ao próprio participante | Participante | Média | Sprint 4 | Planejado |
| **PB22** | Consultar inscrições de um evento específico | Administrador | Média | Sprint 4 | Planejado |
| **PB23** | Cancelar inscrição de participante pelo administrador | Administrador | Média | Sprint 4 | Planejado |
| **PB24** | Cancelar própria inscrição ativa | Participante | Média | Sprint 4 | Planejado |
| **PB25** | Atualizar automaticamente vagas disponíveis após cancelamento | Sistema | Alta | Sprint 4 | Planejado |
| **PB26** | Permitir nova inscrição após cancelamento anterior | Participante | Média | Sprint 4 | Planejado |
| **PB27** | Exibir link de transmissão apenas para participantes com inscrição ativa | Participante | Média | Sprint 4 | Planejado |
| **PB28** | Calcular e apresentar custo estimado de uma exposição | Administrador | Média | Sprint 5 | Planejado |
| **PB29** | Calcular e apresentar custo estimado de uma apresentação musical | Administrador | Média | Sprint 5 | Planejado |
| **PB30** | Calcular e apresentar custo estimado de uma oficina | Administrador | Média | Sprint 5 | Planejado |
| **PB31** | Disponibilizar consultas externas somente de leitura sobre dados básicos | Sistema externo | Baixa | Sprint 6 | Planejado |
| **PB32** | Permitir consulta externa da quantidade e existência de vagas | Sistema externo | Baixa | Sprint 6 | Planejado |
| **PB33** | Validar dados informados e apresentar mensagens claras para operações inválidas | Todos | Alta | Contínuo | Em andamento |
| **PB34** | Revisar interface e consistência dos fluxos de administrador e participante | Todos | Média | Transversal | Planejado |
| **PB35** | Preparar instruções de execução, demonstração e documentação final | Equipe | Média | Sprint 6 | Planejado |
| **PB36** | Permitir escolha de perfil e identificação do participante pelo código | Todos | Alta | Sprint 2 | Planejado |
| **PB37** | Definir e aplicar o armazenamento dos dados em memória | Equipe | Média | Sprint 2 | Planejado |
| **PB38** | Elaborar e executar casos de teste dos fluxos principais de cada Sprint | Equipe | Alta | Contínuo | Em andamento |
| **PB39** | Registrar cada Sprint (objetivo, concluídos, pendências e dificuldades) | Equipe | Média | Contínuo | Em andamento |

---

## Registro dos Sprints (PB39)

### Sprint 1 — Preparação e Modelagem
* **Objetivo:** Estruturar o ambiente colaborativo da equipe, definir os papéis do Scrum, consolidar a arquitetura orientada a objetos em UML e priorizar o Product Backlog para o início do desenvolvimento
* **Itens Concluídos:** `PB01`, `PB02` e `PB03`
* **Atividades Realizadas e Decisões Tomadas:**
  * Criação do repositório `sankofa-eventos` no GitHub com fluxo baseado em Pull Requests e configuração do quadro Scrum no Trello com checklists da Definição de Pronto.
  * Consolidação de duas versões iniciais do diagrama de classes em uma modelagem unificada (v3), delegando à própria classe `Evento` o controle de suas vagas disponíveis (`vagas_disponiveis()`) e adotando exceções de domínio para tratamento de erros de negócio.
  * Uso da enumeração `StatusInscricao` (`ATIVA`, `CANCELADA`) e modelagem dos diagramas de sequência para os fluxos principais de Administrador e Participante.
* **Dificuldades Encontradas:** Alinhamento inicial entre as propostas de modelagem da equipe sobre a distribuição de responsabilidades entre a controladora `CEPC` e as entidades de domínio, superado durante a revisão arquitetural conjunta.
* **Pendências:** Nenhuma pendência para o Sprint 1; início da codificação da estrutura base e entidades de eventos programado para o Sprint 2.

### Sprint 2 — Estrutura Base e Gestão de Eventos
* **Objetivo:** Entregar a primeira versão executável da aplicação, com escolha de perfil e o cadastro e a consulta dos três tipos de evento cultural.
* **Itens Concluídos:** `PB04`, `PB05`, `PB06`, `PB07`, `PB08`, `PB09`, `PB10`, `PB11`, `PB12`, `PB36` e `PB37`
* **Atividades Realizadas e Decisões Tomadas:**
  * Criação do ponto de entrada `main.py` e da classe `Aplicacao`, que permite escolher entre os perfis Administrador e Participante, cada um com o seu menu (`MenuAdministrador` e `MenuParticipante`).
  * Implementação da classe abstrata `Evento` (`ABC` e `@abstractmethod`) e das subclasses `Exposicao`, `ApresentacaoMusical` e `Oficina`, que herdam de `Evento` e chamam `super().__init__()`. Cada subclasse implementa `obter_categoria()`, `obter_detalhes()` e `calcular_custo()`.
  * Encapsulamento com atributos protegidos (`_codigo`, `_titulo`, ...) e métodos de acesso `get_...()`.
  * Validação com o método `validar_dados()`, que retorna `True` ou `False`: código e título obrigatórios, duração e capacidade não negativas e, na apresentação musical, link de transmissão válido quando informado. Nas subclasses, `validar_dados()` reaproveita a validação da classe mãe com `super().validar_dados()`.
  * Igualdade entre eventos pelo código com `__eq__` (RN01), o que impede o cadastro de códigos repetidos, sem diferenciar maiúsculas e minúsculas. O `__str__` mostra os dados básicos do evento.
  * Listagem da programação usando polimorfismo: o `CEPC` chama `obter_dados_basicos()` e `obter_detalhes()` sem precisar saber o tipo do evento.
  * O participante consulta os detalhes e as vagas de um evento, mas não vê o link de transmissão. O administrador vê os detalhes completos, incluindo o link.
  * Dados armazenados apenas em memória, em listas dentro do `CEPC` (PB37).
  * Execução dos casos de teste do Sprint 2 (`testes/teste_sprint2.py`, 8 testes).
* **Dificuldades Encontradas:** Separar o que é responsabilidade dos menus (ler e conferir o que o usuário digita) do que é regra de negócio (classes de domínio). A equipe decidiu que nenhuma classe de domínio usa `input()` ou `print()`.
* **Pendências:** Cadastro de participantes e inscrições, planejados para o Sprint 3.

### Sprint 3 — Participantes e Inscrições
* **Objetivo:** Permitir o cadastro de participantes e a inscrição em eventos, respeitando as regras de vagas e de inscrição repetida.
* **Itens Concluídos:** `PB13`, `PB14`, `PB15`, `PB16`, `PB17`, `PB18`, `PB19` e `PB20`
* **Atividades Realizadas e Decisões Tomadas:**
  * Implementação da classe `Participante`, com validação de campos obrigatórios e de formato do e-mail, e igualdade pelo código com `__eq__`.
  * Identificação do participante apenas pelo código, sem senha (PB36), a partir do menu do participante.
  * Implementação da classe `Inscricao`, ligando um `Participante` a um `Evento`. O código da inscrição é gerado pelo `CEPC` em sequência (`INS001`, `INS002`, ...) e a data é registrada automaticamente.
  * O status da inscrição passou a ser representado por campos estáticos da classe (`Inscricao.ATIVA` e `Inscricao.CANCELADA`) no lugar da enumeração `StatusInscricao` prevista no Sprint 1, para manter o código dentro dos conteúdos vistos em aula.
  * Regras de inscrição no `CEPC`: evento lotado ou com capacidade zero não aceita inscrição (RN02), o participante não pode ter duas inscrições ativas no mesmo evento (RN03) e pode se inscrever em eventos diferentes. Antes de confirmar, o menu mostra o evento e as vagas.
  * A programação passou a ser exibida sempre em ordem de data: cada evento é inserido na posição certa da lista no momento do cadastro.
  * Execução dos testes de regressão do Sprint 2 e dos casos de teste do Sprint 3 (`testes/teste_sprint3.py`, 11 testes).
* **Dificuldades Encontradas:** Definir onde ficaria o controle de vagas. A equipe manteve a decisão do Sprint 1: cada `Evento` guarda as suas inscrições e calcula `vagas_disponiveis()`, contando apenas as inscrições ativas (RN08).
* **Pendências:** Consulta e cancelamento de inscrições, que ficaram para o Sprint 4.

### Sprint 4 — Integração, Testes e Método Main (Incremento 4)
* **Objetivo:** Integrar todas as partes da aplicação, testar o sistema completo e implementar o método `main` para carregar os dados e simular a interação com o sistema, conforme solicitado para o Incremento 4.
* **Itens Concluídos:** `PB38` (testes dos fluxos principais) e a integração dos itens dos Sprints anteriores. Junto com a integração foram finalizados os fluxos de consulta e cancelamento de inscrições (`PB21` a `PB27`), necessários para que os dois perfis funcionassem de ponta a ponta.
* **Atividades Realizadas e Decisões Tomadas:**
  * **Método main:** a função `main()` do arquivo `main.py` cria o `CEPC`, carrega os dados de demonstração com `carregar_dados_demonstracao()` e abre a aplicação para a interação pelos menus dos dois perfis. Também aceita `--vazio` (sistema sem dados) e `--testes` (executa todos os testes).
  * **Carga de dados:** o arquivo `src/dados_demonstracao.py` cadastra 5 eventos (2 exposições, 2 apresentações musicais e 1 oficina), 3 participantes e 3 inscrições usando os próprios métodos do `CEPC`, de modo que as regras de negócio também valem para os dados carregados. Os dados já deixam prontos os casos para demonstrar: evento lotado, evento sem vagas, inscrição ativa, inscrição cancelada e evento com e sem transmissão.
  * **Integração:** o participante consulta as suas inscrições e cancela apenas as suas; o administrador consulta as inscrições de um evento e cancela qualquer inscrição. O cancelamento não apaga o registro, apenas muda o status, e a vaga é liberada automaticamente (RN04), permitindo nova inscrição. O link de transmissão só é exibido para quem tem inscrição ativa na apresentação musical (RN05).
  * **Interface `ConsultaEventos`:** classe abstrata apenas com métodos abstratos, implementada pelo `CEPC`, para consultas externas somente de leitura (dados básicos e vagas).
  * **Testes:** todos os testes foram reunidos no executor `testes/executar_testes.py`, acionado por `python main.py --testes`. São 38 testes ao todo: 8 do Sprint 2, 11 do Sprint 3 e 19 do Sprint 4, incluindo um teste que confere a situação dos dados de demonstração carregados pelo `main`. Todos passaram.
  * **Simulação da interação:** o sistema foi executado com os dados carregados, percorrendo pelos menus os fluxos do administrador (listar programação, consultar evento, consultar inscrições de um evento, cancelar inscrição) e do participante (entrar pelo código, consultar programação, inscrever-se, consultar inscrições, cancelar e obter o link de transmissão).
  * **Simplificação do código:** o código foi revisado para usar apenas conteúdos vistos em aula. Foram trocados anotações de tipo, `@property`, `Enum`, herança múltipla e list comprehensions por getters simples, campos estáticos e laços `for`. As validações do domínio passaram a retornar `True` ou `False`, e o tratamento de exceção (`try/except`) ficou apenas nos menus, para entradas digitadas de forma errada (número ou data).
* **Dificuldades Encontradas:** Garantir que as funcionalidades dos Sprints anteriores continuassem funcionando depois da integração e da simplificação do código. Os testes de regressão dos Sprints 2 e 3 foram executados novamente a cada mudança.
* **Pendências:** Exibição do custo estimado dos eventos no menu do administrador (`PB28` a `PB30`; o método `calcular_custo()` já existe em cada tipo de evento) e documentação final (`PB35`), planejadas para os próximos Sprints. O questionário do Incremento 4 é respondido individualmente por cada integrante.
