# 🧠 Como medir a memória de uma IA — dados externos e a nossa régua interna

> **Correção pública — 2026-12-28.** A primeira versão deste guia apresentou
> faixas numéricas de Aprendiz a Lendária como se fossem uma régua geral de
> comparação. Isso estava errado: aqueles cortes eram uma convenção interna
> da Colmeia e não tinham base externa pesquisada. Corrigimos este arquivo
> para separar, sem misturar:
>
> - **(A) dados reais externos**, cada um com fonte e link; e
> - **(B) a régua interna da Colmeia**, criada por nós apenas para acompanhar
>   a evolução do nosso próprio sistema.
>
> A régua interna **não é padrão de mercado, benchmark oficial nem medida
> universal de inteligência**.

## A conclusão honesta da pesquisa

Nas fontes primárias e oficiais consultadas, encontramos benchmarks,
arquiteturas e modelos de maturidade — mas **nenhum padrão universal que
converta quantidade de arquivos, MB, skills ou automações em um “nível de
inteligência”**.

Portanto:

- contar arquivos e medir tamanho serve como **inventário**;
- arquitetura mostra **como** a memória está organizada;
- benchmark mede **desempenho em tarefas definidas**;
- modelo de maturidade descreve **escopo de operação e orquestração**;
- nenhum desses elementos, sozinho, prova “inteligência”.

Também não tratamos unidades diferentes como equivalentes: um documento de
um corpus RAG, uma carta de memória, um bloco em contexto e um token são
coisas diferentes.

---

## A. O que os dados reais externos mostram

### 1. Tipos de memória: semântica, episódica e procedural

A documentação oficial do LangGraph distingue memória de curto prazo
(limitada à conversa/thread) de memória de longo prazo (mantida entre
sessões). Para a memória de longo prazo, ela usa três tipos:

| Tipo | O que guarda | Exemplo em agente |
|---|---|---|
| Semântica | fatos | fatos sobre uma pessoa ou projeto |
| Episódica | experiências | ações e acontecimentos passados |
| Procedural | instruções e regras | prompt/instruções do agente |

**Como isso ajuda a medir:** antes de contar volume, verifique se o sistema
separa fatos, experiências e procedimentos — ou se mistura tudo em um bloco
sem estrutura.

Fonte: [LangChain/LangGraph — Memory overview](https://docs.langchain.com/oss/python/concepts/memory)

### 2. Arquitetura em camadas: contexto pequeno, arquivo pesquisável

O MemGPT propõe “virtual context management”: uma parte pequena fica no
contexto principal e o restante fica em armazenamento externo, de onde pode
ser buscado e trazido quando necessário. A arquitetura separa contexto
principal, armazenamento de recordação e armazenamento de arquivo.

No teste **Deep Memory Retrieval** publicado pelos autores, os resultados
foram:

| Modelo-base | Sem MemGPT | Com MemGPT |
|---|---:|---:|
| GPT-3.5 Turbo | 38,7% | 66,9% |
| GPT-4 | 32,1% | 92,5% |
| GPT-4 Turbo | 35,3% | 93,4% |

Esses números pertencem à tarefa, aos modelos e ao protocolo daquele
artigo. Eles mostram que arquitetura e recuperação importam naquele teste;
**não viram uma régua geral para classificar outros sistemas**.

Fonte: [Packer et al. — MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/html/2310.08560)

### 3. Limites operacionais publicados pelo Letta

A documentação atual do Letta publica recomendações concretas para suas
próprias abstrações:

| Abstração | Recomendação/limite publicado |
|---|---|
| Memory Blocks | recomendado abaixo de 50 mil caracteres; recomendado abaixo de 20 blocos por agente |
| Files | limite de 5 MB; recomendado abaixo de 100 arquivos por agente |
| Archival Memory | passagens de 300 tokens; quantidade ilimitada |
| External RAG | ilimitado; a documentação usa RAG externo no exemplo de milhões de documentos |

Esses são **parâmetros de produto do Letta**, não uma tabela universal de
maturidade. Eles são úteis porque mostram uma decisão real de arquitetura:
pouca informação crítica pode ficar sempre em contexto; volumes maiores
precisam ser arquivados e recuperados sob demanda.

Fonte: [Letta Docs — Context hierarchy](https://docs.letta.com/v1-sdk/memory/context-hierarchy)

### 4. LoCoMo: memória longa se mede por tarefas, não só por tamanho

O LoCoMo avalia memória conversacional de muito longo prazo com perguntas,
resumo de eventos e geração de diálogo. O artigo descreve 10 diálogos muito
longos, com média de aproximadamente 600 turnos e 16 mil tokens por
conversa, distribuídos em até 32 sessões.

Os autores relatam que modelos de contexto longo e RAG melhoraram o QA em
12–20%, mas continuaram 36% abaixo do nível humano no conjunto relatado —
e 41% abaixo no raciocínio temporal.

**Como isso ajuda a medir:** uma base grande precisa ser testada em
perguntas de uma etapa, várias etapas, tempo, causalidade e perguntas
adversariais. Volume sem teste não demonstra recuperação correta.

Fonte: [Maharana et al. — Evaluating Very Long-Term Conversational Memory of LLM Agents](https://aclanthology.org/2024.acl-long.747.pdf)

### 5. LongMemEval: cinco capacidades observáveis

O LongMemEval contém 500 perguntas criadas para avaliar:

1. extração de informação;
2. raciocínio entre sessões;
3. raciocínio temporal;
4. atualização de conhecimento;
5. abstenção quando a informação não existe.

Ele oferece duas configurações: **LongMemEval-S**, com aproximadamente
115 mil tokens por problema, e **LongMemEval-M**, com 500 sessões e cerca
de 1,5 milhão de tokens. O artigo relata queda de 30–60% de LLMs de contexto
longo na configuração S.

**Como isso ajuda a medir:** em vez de perguntar apenas “quantos arquivos
existem?”, teste se o sistema encontra, combina, atualiza, situa no tempo
e reconhece quando não sabe.

Fonte: [Wu et al. — LongMemEval, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf)

### 6. Escala de corpus RAG: maior não significa automaticamente melhor

Um estudo controlado sobre o EnterpriseRAG-Bench variou o corpus em 28
níveis aninhados, de **1.144 documentos / 1,7 milhão de tokens** até
**511.959 documentos / aproximadamente 601 milhões de tokens**, mantendo
perguntas e documentos adversariais fixos.

O estudo encontrou uma virada dependente da escala: o File-System Agent
liderava nos níveis menores, mas o BM25 passou à frente por volta de
**10 milhões de tokens do corpus** e liderou nos níveis maiores
compartilhados. A conclusão publicada não é “maior é melhor”; é que a
estratégia de descoberta precisa mudar conforme o corpus cresce.

**Como isso ajuda a medir:** registre documentos e tokens como escala do
teste, mas avalie também precisão, custo de consulta e latência. Não
compare diretamente esses documentos com cartas de memória de outro
sistema.

Fonte: [Wang et al. — BM25 Wins at Scale](https://arxiv.org/html/2607.26497)

### 7. Maturidade de agentes: a Salesforce mede orquestração, não MB

O modelo de maturidade agentic da Salesforce vai do Nível 0 ao Nível 4:

| Nível Salesforce | Escopo publicado |
|---|---|
| 0 | regras fixas e tarefas repetitivas |
| 1 | agentes de recuperação de informação |
| 2 | orquestração simples em um domínio |
| 3 | orquestração complexa em vários domínios |
| 4 | orquestração multiagente |

É um **modelo de fornecedor**, útil como referência de escopo operacional.
Ele não classifica tamanho de memória nem transforma automação em pontos
de inteligência.

Fonte: [Salesforce — Agentic Maturity Model](https://www.salesforce.com/au/news/stories/agentic-maturity-model/?bc=OTH)

---

## Como medir sem inventar uma régua universal

Use quatro blocos separados:

### 1. Inventário — o que existe

Conte e publique o método:

- arquivos/cartas de memória;
- tamanho total, sem converter MB em inteligência;
- documentos ou registros, deixando claro o que conta como um item;
- skills/procedimentos;
- automações ativas;
- data e ferramenta da medição.

### 2. Arquitetura — como está organizado

Verifique:

- existe memória durável entre sessões?
- fatos, experiências e procedimentos estão separados?
- o que fica em contexto, o que fica arquivado e o que é buscado?
- há índice, busca e paginação?
- fatos novos atualizam registros antigos ou apenas acumulam cópias?

### 3. Desempenho — o que o sistema acerta

Crie perguntas próprias e registre o resultado. As cinco capacidades do
LongMemEval são um roteiro externo útil: extração, várias sessões, tempo,
atualização e abstenção. Declare conjunto, modelo, protocolo e data. Sem
isso, não apresente uma nota como benchmark.

### 4. Operação e prova — como trabalha e como demonstra

Verifique:

- regras viraram checklist, script ou bloqueio no caminho real?
- erros geram correções e mudanças de procedimento?
- há automações e registros de execução?
- cada entrega tem arquivo, data, checksum ou outra prova verificável?
- agentes especializados coordenam vários domínios com supervisão?

---

## B. Régua interna da Colmeia

Os nomes **Aprendiz, Operária, Especialista, Mestra e Lendária são nossos**.
Eles servem para acompanhar a evolução da Colmeia ao longo do tempo, não
para declarar que outro sistema é melhor ou pior.

A nova versão da régua **não usa cortes numéricos de arquivos, MB, skills
ou jobs**. Volume entra apenas como inventário ao lado da classificação.
As faixas abaixo usam capacidades observáveis. A correspondência com tipos
de memória vem da taxonomia do LangGraph; as dimensões de teste vêm do
LongMemEval; a referência de orquestração vem do modelo da Salesforce.
A decisão de agrupar essas referências nestes cinco nomes é uma
**convenção interna da Colmeia**.

| Faixa interna | Critério observável |
|---|---|
| 🌱 **Aprendiz** | A memória útil está principalmente na sessão ou em anotações soltas. Não há separação clara entre fatos, experiências e procedimentos, nem recuperação confiável entre sessões. |
| 🐝 **Operária** | Existe memória durável entre sessões e recuperação deliberada de pelo menos fatos **ou** procedimentos. Experiências podem existir como histórico bruto; atualização e verificação ainda são irregulares. |
| 🔧 **Especialista** | Fatos, experiências e procedimentos estão identificáveis como memória semântica, episódica e procedural. Há índice/busca, rotina de atualização e caminho para transformar erro em lição procedural. |
| 👑 **Mestra** | Além da faixa anterior: registros têm procedência e data quando isso importa; correções substituem ou marcam versões antigas; há regras contra inventar resposta; verificações recorrentes e provas independentes acompanham entregas e automações. |
| ⭐ **Lendária** | Além da faixa anterior: o sistema mantém uma avaliação repetível do próprio desempenho — perguntas, protocolo, resultados e falhas registrados — e opera fluxos multiagente/multidomínio com governança e auditoria. Reservamos este nome para quando essa prova de desempenho existir; tamanho sozinho nunca promove para esta faixa. |

### O que não fazemos mais

- Não somamos pontos por quantidade de arquivos ou MB.
- Não dizemos que uma faixa equivale a um benchmark externo sem ter
  executado esse benchmark.
- Não chamamos a régua interna de “régua pública oficial”.
- Não usamos a classificação para prometer inteligência, receita ou
  resultado que não foi medido.

## Onde a Colmeia se coloca — somente pela régua interna

Medição local de **2026-12-28**: 764 cartas na raiz · 2.560 arquivos `.md`
no Cérebro · 64 MB · 234 cartas de setor · 32 travas · aproximadamente
21 MB de catálogo de erros · 12 skills · 391 automações ativas.

**Classificação interna atual: MESTRA.**

Motivo, pela nossa régua: o sistema mantém memória durável separada por
cartas e setores, procedimentos e travas, catálogo de erros, automações,
medições e provas registradas. **Não estamos declarando uma nota em
LoCoMo ou LongMemEval**: nenhum desses benchmarks foi executado pelo
Cérebro da Colmeia nesta medição. Por isso não usamos a faixa interna
Lendária, que passa a exigir avaliação repetível de desempenho.

Detalhes e histórico das medições locais:
[`CRESCIMENTO-DO-CEREBRO.md`](CRESCIMENTO-DO-CEREBRO.md).

---

## Fontes consultadas

- LangChain/LangGraph — *Memory overview*:
  https://docs.langchain.com/oss/python/concepts/memory
- Letta — *Context hierarchy*:
  https://docs.letta.com/v1-sdk/memory/context-hierarchy
- Packer et al. — *MemGPT: Towards LLMs as Operating Systems*:
  https://arxiv.org/html/2310.08560
- Maharana et al. — *Evaluating Very Long-Term Conversational Memory of
  LLM Agents* (LoCoMo):
  https://aclanthology.org/2024.acl-long.747.pdf
- Wu et al. — *LongMemEval: Benchmarking Chat Assistants on Long-Term
  Interactive Memory*:
  https://proceedings.iclr.cc/paper_files/paper/2025/file/d813d324dbf0598bbdc9c8e79740ed01-Paper-Conference.pdf
- Wang et al. — *BM25 Wins at Scale: A Scaling Study of
  Retrieval-Augmented Generation Paradigms*:
  https://arxiv.org/html/2607.26497
- Salesforce — *The Agentic Maturity Model*:
  https://www.salesforce.com/au/news/stories/agentic-maturity-model/?bc=OTH

*Guia público do Sistema Colmeia. Dados externos pertencem às suas fontes;
a régua de cinco nomes é uma convenção interna da Colmeia.*
