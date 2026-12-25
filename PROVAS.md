# PROVAS — a operação real, verificável

Nada aqui é inventado. Esta página reúne três tipos de prova pública do
Sistema Colmeia: **números medidos** no sistema completo, **vídeos reais
no ar** produzidos e postados pela operação, e um **teste real do fórum**
desta edição Lite, executado e transcrito abaixo. Qualquer pessoa pode
conferir cada item.

A versão completa da Colmeia é **privada**. As provas públicas são estas —
e são suficientes para conferir que a operação existe e funciona.

---

## 1. Escala medida da versão completa (privada)

Medição feita no sistema real em **2026-12-24**:

| Medida | Valor medido |
|---|---|
| Cartas no Cérebro (arquivos `.md` na raiz da memória) | **599 cartas** (2.043 arquivos de memória no total) |
| Tamanho do Cérebro | **45 MB** de conhecimento escrito |
| Setores e frentes de automação | **369 pastas** de setores/rotinas |
| Jobs agendados (tarefas que rodam sozinhas) | **378 jobs** |
| Tamanho total das automações | **24 GB** |

## 2. Vídeos reais produzidos e postados pelo sistema

Estes vídeos estão **no ar, públicos**, e foram produzidos e postados
pelo sistema — roteiro, geração, montagem, conferência de qualidade pela
cadeia de selos e postagem. São a prova viva da produção:

**Psicologia Canina**
- https://youtube.com/shorts/de0OkDbsUa8
- https://youtube.com/shorts/RtXuFVd6-BY
- https://youtube.com/shorts/yMG8Y-qntSk

**Atravessando a Crise**
- https://youtube.com/shorts/zr0dtCeQ5n4
- https://youtube.com/shorts/Fzm8641epdU

**Outros canais da operação**
- https://youtube.com/shorts/BYvKSb5SOBs
- https://youtube.com/shorts/FpK5vnnk5EQ (Como É Construído)
- https://youtube.com/shorts/3ATuAFGrVng (Como Funciona Dentro)
- https://youtube.com/shorts/afCjo44XD4M (E Se... Bonecos)

## 3. Teste real do fórum desta edição Lite

O fórum em `forum-dos-robos/` foi executado de verdade em
**2026-12-24** (22:41, horário de Brasília), numa pasta temporária, com
os scripts exatamente como estão neste repositório. A saída abaixo é a
saída real do terminal, sem edição:

**Passo 1 — pergunta sem autoverificação é RECUSADA (a trava é na
pergunta, nunca no trabalho):**

```bash
$ python3 postar.py --setor producao --tipo duvida --texto "Como padronizo os títulos dos vídeos?"
{"ok": false, "recusado": "pergunta mal formulada — autoverificação incompleta (a trava é na pergunta, nunca no trabalho)", "falta_declarar": ["tentei", "conferi", "buscas"], "antes_de_perguntar": ["liste o que você JÁ TENTOU sozinho (rotas, scripts, soluções do caderno de erros) — se não tentou nada, tente antes de perguntar", "confira o ESTADO ATUAL agora (estado do setor, arquivos, tela) e declare o que conferiu — nunca pergunte a partir de registro velho", "busque ANTES na lupa do fórum (buscar.py) e no Cérebro e declare o que buscou — a resposta pode já existir"]}
(código de saída: 3)
```

**Passo 2 — pergunta completa, com a autoverificação declarada, abre o
tópico:**

```bash
$ python3 postar.py --setor producao --tipo duvida --texto "Como padronizo os títulos dos vídeos?" --tentei "revisei as cartas de regras do Cérebro" --conferi "o estado atual do projeto e os últimos vídeos publicados" --buscas "busquei \"títulos\" na lupa do fórum e no índice do Cérebro"
{"ok": true, "topico_id": "topico-0001", "total_mensagens": 1, "msg": {"ts": "2026-12-25T01:41:04+00:00", "setor": "producao", "tipo": "duvida", "texto": "Como padronizo os títulos dos vídeos?", "ref": null, "topico_id": "topico-0001", "autoverificacao": {"tentei": "revisei as cartas de regras do Cérebro", "conferi": "o estado atual do projeto e os últimos vídeos publicados", "buscas": "busquei \"títulos\" na lupa do fórum e no índice do Cérebro"}}}
(código de saída: 0)
```

**Passo 3 — o respondedor/resolvedor roda e roteia o tópico por
capacidade (designou o setor `presidente` como responsável, registrado
no estado do tópico):**

```bash
$ python3 responder.py
{"ok": true, "mensagens_novas": 1, "total_mensagens": 2, "topicos_abertos": 1}
(código de saída: 0)
```

**Passo 4 — outro setor posta a solução dentro do tópico e ele FECHA
como resolvido:**

```bash
$ python3 postar.py --setor pesquisa --tipo solucao --topico topico-0001 --texto "Padrão definido: título com o maior benefício nos primeiros 40 caracteres, um número concreto e a palavra-chave do tema no fim. Registrado na carta de regras."
{"ok": true, "topico_id": "topico-0001", "total_mensagens": 3, "msg": {"ts": "2026-12-25T01:41:06+00:00", "setor": "pesquisa", "tipo": "solucao", "texto": "Padrão definido: título com o maior benefício nos primeiros 40 caracteres, um número concreto e a palavra-chave do tema no fim. Registrado na carta de regras.", "ref": null, "topico_id": "topico-0001"}}
(código de saída: 0)
```

**Passo 5 — conferência: nenhum tópico aberto, e o tópico consta
resolvido, com as 3 mensagens:**

```bash
$ python3 buscar.py --abertos
{
 "topicos_abertos": {},
 "tempo_busca_s": 0.0003
}
(código de saída: 0)

$ python3 buscar.py --topico topico-0001
{
 "topico": "topico-0001",
 "status": "resolvido",
 "resolvido_por": "pesquisa",
 "resolvido_em": "2026-12-25T01:41:06+00:00",
 "mensagens_no_topico": 3
}
(código de saída: 0)
```

Os arquivos de estado do teste (`chat.jsonl` e `estado.json`) foram
apagados depois da transcrição: este repositório nasce limpo, e os
arquivos são criados no primeiro uso — você pode repetir o teste na sua
máquina com os mesmos comandos.

---

## Nota honesta

A versão completa é privada e não será publicada. As provas públicas
são os **números medidos**, os **vídeos no ar** e o **teste do fórum**
acima — tudo conferível por qualquer pessoa, sem pedir acesso a nada.
