# COMO USAR — montar a sua Colmeia

Guia passo a passo para sair do zero com qualquer assistente de IA que
leia e escreva arquivos (o desenho original usa o Muse, da Meta).

## Passo 1 — Baixe o esqueleto

```bash
git clone https://github.com/hiagopressidone/colmeia.git minha-colmeia
cd minha-colmeia
```

## Passo 2 — Apresente o dono (USER.md)

Abra `USER.md` e preencha: nome, idioma, fuso, como você gosta de
receber as coisas e quais são os seus limites (ex.: "gastar só com a
minha ordem"). É curto de propósito.

## Passo 3 — Dê uma alma ao presidente (SOUL.md)

Em `SOUL.md`, defina nome, papel e jeito do seu agente principal.
Escreva como ele deve falar com você e os 3–5 valores que não mudam.
Poucas linhas fortes valem mais que páginas genéricas.

## Passo 4 — Escreva o manual inicial (AGENTS.md)

Em `AGENTS.md`, deixe só as regras verdadeiras do seu projeto hoje:
o fluxo de uma entrega, as convenções de formato e a regra de ouro
(quem produz não aprova). O manual cresce com o projeto — cada erro
novo adiciona uma linha.

## Passo 5 — Semeie a memória (MEMORY.md + cerebro/)

- `MEMORY.md`: o que é o projeto, objetivo, público e 3–5 fatos centrais.
- `cerebro/`: ajuste o `INDICE.md` e reescreva as cartas de exemplo com
  as suas regras reais. Comece com 3 cartas: regras, erros, decisões.

## Passo 6 — Desenhe os seus setores

Em `setores/MAPA-DE-SETORES.md`, apague os papéis que não precisa e
adicione os seus. Para cada setor que for operar de verdade, crie a
carta dele a partir de `setores/CARTA-MODELO-DE-SETOR.md`.

## Passo 7 — Ligue o fórum

```bash
cd forum-dos-robos
python3 postar.py --setor presidente --tipo aviso \
  --texto "Fórum da Colmeia iniciado."
python3 buscar.py --abertos
python3 responder.py
```

Agende o `responder.py` a cada minuto (cron, agendador do sistema ou do
seu assistente) para o fórum responder sozinho.

## Passo 8 — Primeira ordem

Abra o seu assistente de IA nesta pasta e diga:

> "Você é o presidente desta Colmeia. Leia SOUL.md, AGENTS.md,
> MEMORY.md, USER.md e o cerebro/INDICE.md antes de qualquer coisa.
> Depois me diga, em poucas linhas, o que entendeu do projeto e qual é
> a primeira tarefa que você faria."

A partir daí, trabalhe normalmente — e cobre do presidente as três
disciplinas do sistema: **consultar o Cérebro antes, registrar tudo no
fórum/Cérebro durante, e só entregar com selo depois**.

## Manutenção semanal (15 minutos)

- Ler os tópicos abertos do fórum (`buscar.py --abertos`) e cobrar os
  responsáveis.
- Ler as lições novas de `cerebro/ERROS-E-LICOES.md` e conferir se
  viraram regra onde deviam.
- Atualizar `MEMORY.md` com os fatos que mudaram.
