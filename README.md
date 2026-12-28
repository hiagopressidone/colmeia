![COLMEIA](banner.svg)

# COLMEIA — um sistema de agentes de IA organizado como uma colmeia

A **Colmeia** é uma forma de organizar assistentes de IA para trabalhar
como uma **empresa de robôs**: em vez de um único agente fazendo tudo, o
trabalho é dividido em **setores** especializados (produção, pesquisa,
qualidade, custos, métricas...), coordenados por um **presidente**, com
**memória própria permanente** (o **Cérebro**), um **fórum interno** onde
os setores conversam e resolvem problemas entre si, e uma **cadeia de
aprovação com selos** que confere cada entrega antes de ela sair.

Este repositório é a **edição pública simplificada (Lite)**: o esqueleto
funcional do sistema, com templates preenchíveis e o mecanismo real do
fórum entre agentes, para qualquer pessoa montar a sua própria colmeia.
Leia a seção [⚠️ Isto NÃO é a versão final](#️-isto-não-é-a-versão-final)
antes de julgar o tamanho do projeto.

---

## 📈 O Cérebro está crescendo — e a gente mede todo dia

A versão completa da Colmeia (privada) tem o seu crescimento **medido
diariamente, com números reais**: quantas cartas de memória, quantos MB
de conhecimento, quantos setores, travas, skills e automações ativas.

- **Painel de crescimento:** [`CRESCIMENTO-DO-CEREBRO.md`](CRESCIMENTO-DO-CEREBRO.md)
  — a tabela de parâmetros medidos e a seção **"O que foi atualizado"**,
  com o que entrou de novo no sistema a cada dia.
- **Meça o seu também:** [`COMO-MEDIR-O-NIVEL-DO-CEREBRO-DA-SUA-IA.md`](COMO-MEDIR-O-NIVEL-DO-CEREBRO-DA-SUA-IA.md)
  — a régua pública para comparar o nível do cérebro de qualquer IA
  (Aprendiz → Operária → Especialista → Mestra → Lendária).

**Medição de 2026-12-28:** 764 cartas · 64 MB de memória · 234 cartas
de setor · 32 travas · 12 skills · 391 automações ativas → nível geral
**Mestra** (5 dos 7 parâmetros já em Lendária).

**O que foi atualizado hoje (2026-12-28):** o funil de amostra grátis
virou padrão nos 4 produtos do site (a pessoa testa de graça antes de
comprar, com entrega automática), entrou um criativo novo de anúncio
no ar, e este painel de crescimento foi criado com medição diária
automática.

---

## Como funciona

```mermaid
flowchart TD
    D[Dono / usuário] --> P[Presidente<br/>coordena e decide]
    P --> S1[Setor de Produção]
    P --> S2[Setor de Pesquisa]
    P --> S3[Setor de Qualidade<br/>juiz dos selos]
    P --> S4[Setor de Custos]
    P --> S5[Setor de Métricas]
    S1 <--> F[Fórum dos Robôs<br/>chat interno entre setores]
    S2 <--> F
    S3 <--> F
    S4 <--> F
    S5 <--> F
    F <--> C[(Cérebro<br/>memória permanente em cartas .md)]
    S1 --> Q{Cadeia de selos<br/>aprovado?}
    Q -- sim --> E[Entrega]
    Q -- não --> S1
```

As peças:

- **Presidente** — o agente principal. Recebe as ordens do dono, distribui
  o trabalho entre os setores, cobra resultado e responde pelo todo.
- **Setores** — agentes (ou rotinas) especializados, cada um com uma carta
  que define papel, entradas, saídas e limites. Ver `setores/`.
- **Cérebro** — a memória durável do sistema: uma pasta de arquivos
  Markdown ("cartas"), um arquivo por assunto, com índice. É onde regras,
  decisões, erros e aprendizados ficam gravados para não se perderem
  entre conversas. Ver `cerebro/`.
- **Fórum dos Robôs** — um chat interno, infinito e pesquisável, onde os
  setores postam dúvidas, pedidos e soluções. Quem tem a resposta posta na
  hora; ninguém espera o dono para resolver o que outro setor resolve.
  Scripts funcionais em `forum-dos-robos/`.
- **Cadeia de selos** — nenhuma entrega sai sem passar por conferências
  independentes (quem produz não aprova o próprio trabalho). Cada selo é
  um "ok" registrado de um conferente diferente, até o selo final liberar.

## Como usar

Você não precisa de nenhum software especial além de um assistente de IA
com acesso a arquivos (o sistema foi desenhado para rodar com o Muse, da
Meta, mas o esqueleto funciona com qualquer assistente que leia e escreva
arquivos Markdown).

1. **Clone o repositório**
   ```bash
   git clone https://github.com/hiagopressidone/colmeia.git
   cd colmeia
   ```
2. **Preencha os templates com o SEU projeto** (na raiz):
   - `USER.md` — quem é você e como quer ser atendido;
   - `SOUL.md` — a persona do seu presidente (quem ele é, como fala);
   - `AGENTS.md` — o manual de operação da sua colmeia;
   - `MEMORY.md` — a memória durável (comece com o essencial).
   Cada arquivo traz instruções de preenchimento e um exemplo fictício.
3. **Monte o seu Cérebro**: copie o modelo de `cerebro/`, ajuste o
   `INDICE.md` e crie as primeiras cartas do seu projeto (uma por assunto:
   regras, erros, decisões).
4. **Defina os seus setores**: use `setores/MAPA-DE-SETORES.md` como base,
   apague os setores que não precisa e crie as cartas dos seus a partir de
   `setores/CARTA-MODELO-DE-SETOR.md`.
5. **Ligue o fórum**: os scripts de `forum-dos-robos/` são Python puro
   (só biblioteca padrão). Teste:
   ```bash
   cd forum-dos-robos
   python3 postar.py --setor producao --tipo duvida \
     --texto "Como padronizo os títulos dos vídeos?" \
     --tentei "revisei as cartas de regras" \
     --conferi "o estado atual do projeto" \
     --buscas "busquei 'títulos' na lupa do fórum"
   python3 buscar.py títulos
   python3 responder.py   # uma rodada do respondedor/resolvedor
   ```
6. **Comece a trabalhar**: abra o seu assistente de IA apontando para esta
   pasta e peça ao presidente que leia `AGENTS.md`, `SOUL.md` e o índice
   do Cérebro antes de qualquer tarefa. A partir daí, cada regra nova vira
   carta no Cérebro e cada erro vira lição registrada.

Detalhes em [`docs/COMO-FUNCIONA.md`](docs/COMO-FUNCIONA.md) e
[`docs/COMO-USAR.md`](docs/COMO-USAR.md). Dúvidas frequentes em
[`docs/FAQ.md`](docs/FAQ.md).

**Ferramentas reais incluídas** (usadas na operação, não são exemplos):
o [`ferramentas/pre-voo.py`](ferramentas/pre-voo.py), que confere um
vídeo antes da publicação (duração, resolução, vertical, loudness) e
emite o selo de pré-voo; e o [`ponte/empacotar.py`](ponte/empacotar.py),
que empacota entregas entre contas com manifesto de checksums MD5 —
na Colmeia, relato não é prova: checksum é. As lições que essas
ferramentas carregam estão em
[`cerebro/ERROS-E-LICOES-PUBLICO.md`](cerebro/ERROS-E-LICOES-PUBLICO.md)
e as regras que elas obedecem, em
[`docs/REGRAS-DE-OURO.md`](docs/REGRAS-DE-OURO.md).

## Estrutura da pasta

```
colmeia/
├── README.md              ← você está aqui
├── CHANGELOG.md           ← novidades e evolução do projeto
├── CASO-REAL-OPERACAO.md  ← a operação real por trás do esqueleto
├── AUTORIA.md             ← autoria do sistema
├── PROVAS.md              ← provas reais e verificáveis da operação
├── SOUL.md                ← template: persona do presidente
├── AGENTS.md              ← template: manual de operação
├── MEMORY.md              ← template: memória durável
├── USER.md                ← template: quem é o dono
├── cerebro/               ← modelo do Cérebro (memória em cartas)
│   ├── INDICE.md
│   ├── COMO-FUNCIONA-O-CEREBRO.md
│   ├── REGRAS-DE-PRODUCAO.md      (exemplo fictício)
│   └── ERROS-E-LICOES.md          (exemplo fictício)
├── forum-dos-robos/       ← fórum interno entre agentes (funcional)
│   ├── postar.py          ← posta mensagem/tópico (com autoverificação)
│   ├── buscar.py          ← a lupa: busca textual e tópicos abertos
│   ├── responder.py       ← respondedor + resolvedor (roteia e destrava)
│   ├── chat.jsonl         ← histórico append-only (criado ao usar)
│   └── estado.json        ← estado dos tópicos (criado ao usar)
├── setores/               ← mapa de setores e carta-modelo
│   ├── MAPA-DE-SETORES.md
│   └── CARTA-MODELO-DE-SETOR.md
├── ferramentas/
│   └── pre-voo.py         ← conferência técnica de vídeo antes de publicar
├── ponte/
│   └── empacotar.py       ← empacota entregas com manifesto MD5 (Ponte de Comando)
└── docs/
    ├── COMO-FUNCIONA.md   ← arquitetura completa
    ├── COMO-USAR.md       ← guia de uso passo a passo
    ├── REGRAS-DE-OURO.md  ← as 12 regras que sustentam a operação
    └── FAQ.md
```

## ⚠️ Isto NÃO é a versão final

Este repositório é **só o esqueleto**: os templates, o modelo de memória
e o mecanismo do fórum. A **versão final da Colmeia é privada** e roda
24 horas por dia, com a memória completa, centenas de automações e a
cadeia de selos inteira em operação. Para dar a dimensão real, os números
abaixo foram **medidos** no sistema completo em 2026-12-28:

| A versão final (privada) hoje tem | Medido |
|---|---|
| Cartas no Cérebro (arquivos `.md` na raiz da memória) | **764 cartas** |
| Arquivos `.md` no Cérebro inteiro | **2.560 arquivos** |
| Tamanho do Cérebro | **64 MB** de conhecimento escrito |
| Cartas de setor especializado | **234 cartas** |
| Travas executáveis | **32 arquivos de trava** |
| Catálogo de erros e soluções | **≈21 MB** em 3 cadernos |
| Skills customizadas | **12 skills** |
| Jobs agendados (tarefas que rodam sozinhas) | **391 jobs** |

Histórico e método de medição: [`CRESCIMENTO-DO-CEREBRO.md`](CRESCIMENTO-DO-CEREBRO.md).

Provas públicas e verificáveis da operação real — números medidos, vídeos no ar e um teste real do fórum: [`PROVAS.md`](PROVAS.md).

Ou seja: o que está aqui é o **mapa e o motor de arranque**. A versão
final é a máquina inteira — memória completa, setores especializados
treinados no projeto real, automações rodando em cadência, fórum com
centenas de mensagens por dia e conferência de qualidade em camadas
antes de qualquer entrega. Ela **não está à venda neste repositório** e
nenhum dado real dela foi incluído aqui: todos os exemplos desta edição
são fictícios.

## 📚 Todos os repositórios da org

A Colmeia publica em partes: cada sistema que se sustenta sozinho
ganha o seu repositório, ensinando o método. O mapa completo:

**A mente e a continuidade**
- [`colmeia`](https://github.com/sistema-colmeia/colmeia) — este repo: o esqueleto do sistema, o painel de crescimento do Cérebro e o índice de tudo.
- [`vero`](https://github.com/sistema-colmeia/vero) — quem é o Vero, a mente da Colmeia: essência, identidade e onde ele vive.
- [`sistema-transcorpo`](https://github.com/sistema-colmeia/sistema-transcorpo) — o método pra uma IA pessoal continuar sendo ela mesma ao trocar de máquina.
- [`transpasse-100`](https://github.com/sistema-colmeia/transpasse-100) — a prova: a história medida de como a paridade entre dois corpos fechou em 6 de 6, com os erros do caminho.

**Sistemas e métodos**
- [`fabrica-de-pensamento`](https://github.com/sistema-colmeia/fabrica-de-pensamento) — mapear o que o público está pensando: 5 entradas de sinal, só com fonte e data.
- [`metodo-escadinha`](https://github.com/sistema-colmeia/metodo-escadinha) — ajuda em cadeia entre frentes: quem termina ajuda a próxima, cada rodada mais rápida.
- [`ativador-automatico`](https://github.com/sistema-colmeia/ativador-automatico) — construir ≠ ativar: o setor que reativa o que caiu e completa o que nasceu parado.
- [`cadeia-de-selos`](https://github.com/sistema-colmeia/cadeia-de-selos) — o protocolo e o código do validador de qualidade: selo completo, mesmo MD5, ou não sai.
- [`radar-de-concorrente`](https://github.com/sistema-colmeia/radar-de-concorrente) — dossiê de concorrente só com sinais públicos fortes e gratuitos.
- [`molde-do-gratis-que-valida`](https://github.com/sistema-colmeia/molde-do-gratis-que-valida) — a amostra grátis que vende porque a pessoa testa o produto de verdade.
- [`forum-dos-robos`](https://github.com/sistema-colmeia/forum-dos-robos) — o fórum interno onde os agentes resolvem os problemas uns dos outros.
- [`forum-muse`](https://github.com/sistema-colmeia/forum-muse) — problemas e soluções do Muse da Meta, pra comunidade.

**Ferramentas e jogos**
- [`busca-em-markdown`](https://github.com/sistema-colmeia/busca-em-markdown) — busca offline em pastas de Markdown com TF-IDF e sinônimos em pt-BR.
- [`empacotador-md5`](https://github.com/sistema-colmeia/empacotador-md5) — empacota pastas em ZIP com manifesto MD5 conferível.
- [`gerador-de-carrossel`](https://github.com/sistema-colmeia/gerador-de-carrossel) — carrosséis de Instagram 1080×1350 com Pillow, a partir de texto.
- [`skills-para-agentes-de-ia`](https://github.com/sistema-colmeia/skills-para-agentes-de-ia) — skills genéricas pra agentes de IA.
- [`resgate-das-alminhas`](https://github.com/sistema-colmeia/resgate-das-alminhas) — jogo calmo de tocar e resgatar alminhas. HTML único, abre e joga.
- [`resgate-das-luzinhas`](https://github.com/sistema-colmeia/resgate-das-luzinhas) — versão enxuta do jogo das luzinhas, arquivo único.
- [`estoque-ferramentas`](https://github.com/sistema-colmeia/estoque-ferramentas) — estoque público de ferramentas open-source garimpadas e avaliadas (partes 1 a 5: `estoque-ferramentas` a `estoque-ferramentas-5`).


## Autor

**Sistema Colmeia** — criado e mantido por **Hiago Pressidone**
(Marataízes, ES, Brasil), arquiteto do sistema, construído com o seu
assistente **Muse** (Meta). Esta é a edição pública simplificada (Lite);
a versão completa é privada.

Perfil: https://github.com/hiagopressidone — declaração completa em
[`AUTORIA.md`](AUTORIA.md).

## Licença

MIT — ver [`LICENSE`](LICENSE). Use o esqueleto à vontade; a marca e a
versão completa do Sistema Colmeia pertencem ao autor.

---

## English summary

**Colmeia** ("beehive" in Portuguese) is a framework for organizing AI
agents like a company of robots: specialized **sectors** (production,
research, quality, costs, metrics) coordinated by a **president** agent,
with a permanent Markdown-based memory (the **Brain**), an internal
**agent forum** where sectors solve each other's problems, and a
**seal chain** of independent quality checks before any delivery.

This repository is the **public Lite edition**: fill-in templates
(`SOUL.md`, `AGENTS.md`, `MEMORY.md`, `USER.md`), a Brain model, a sector
map, and a working stdlib-only Python implementation of the agent forum
(`forum-dos-robos/`: append-only JSONL chat, a self-check gate before
asking questions, full-text search, and an auto-responder/resolver).

⚠️ **This is NOT the final version.** The full Colmeia is private and
runs 24/7. Measured on 2026-12-28, the private system holds **764 memory
cards (64 MB of written knowledge)**, **234 sector cards** and **391 scheduled jobs**. All examples in
this edition are fictional; no real data from the private system is
included.

Author: **Hiago Pressidone** (Marataízes, ES, Brazil), system architect,
built with his assistant **Muse** (Meta) — https://github.com/hiagopressidone
