# COMO FUNCIONA — a arquitetura da Colmeia

## A ideia em uma frase

A Colmeia transforma um assistente de IA em uma **organização**: papéis
separados, memória escrita permanente, comunicação registrada entre os
papéis e conferência independente antes de qualquer entrega.

## As camadas

```
┌─────────────────────────────────────────────────┐
│ DONO — a pessoa: ordens, gosto, decisões finais │
├─────────────────────────────────────────────────┤
│ PRESIDENTE — o agente principal                 │
│   lê SOUL.md (quem é) + AGENTS.md (como opera)  │
│   + MEMORY.md (fatos centrais) + USER.md (dono) │
├─────────────────────────────────────────────────┤
│ SETORES — produção, qualidade, pesquisa,        │
│   custos, métricas... cada um com sua carta     │
├─────────────────────────────────────────────────┤
│ FÓRUM DOS ROBÔS — comunicação entre setores     │
│   dúvidas, pedidos, soluções, avisos            │
├─────────────────────────────────────────────────┤
│ CÉREBRO — memória permanente em cartas .md      │
│   regras, decisões, erros, fatos do projeto     │
├─────────────────────────────────────────────────┤
│ CADEIA DE SELOS — conferência em camadas        │
│   produtor ≠ conferente ≠ liberador             │
└─────────────────────────────────────────────────┘
```

## Como uma ordem atravessa o sistema

1. O **dono** dá a ordem ao **presidente**.
2. O presidente consulta o **Cérebro** (a regra do assunto já existe?)
   e delega ao **setor** certo.
3. O setor produz. Se travar numa dúvida, abre tópico no **fórum** —
   outro setor responde, ou o resolvedor roteia para quem sabe.
4. A entrega vai à **cadeia de selos**: conferentes independentes
   verificam contra a régua do projeto e registram cada selo.
5. Aprovada, a entrega sai. Reprovada, volta ao produtor **com o defeito
   escrito** — e o defeito vira lição no Cérebro.
6. Tudo o que foi aprendido é gravado em cartas na mesma hora. A próxima
   ordem começa mais inteligente que a anterior.

## Por que separar quem faz de quem aprova

Porque agente que confere o próprio trabalho aprova o próprio erro.
A separação produtor × conferente × liberador é o que permite escalar:
mais produção não significa menos qualidade, porque a conferência escala
junto, em camadas independentes (os "selos").

## Por que memória em arquivos Markdown

- **Legível por humanos e por qualquer IA** — sem banco de dados, sem
  ferramenta proprietária.
- **Versionável** — o Cérebro inteiro cabe num repositório git.
- **Durável** — sobrevive à troca de assistente, de modelo e de sessão.
- **Editável à mão** — o dono pode abrir, ler e corrigir a memória do
  sistema como quem lê um caderno.

## Por que um fórum, e não conversa solta

Conversa solta se perde. O fórum é **append-only** (nada se apaga),
**pesquisável** (a lupa acha qualquer solução antiga em segundos) e
**auto-organizado** (autoverificação na pergunta, roteamento por
capacidade na resposta). É a diferença entre "alguém já resolveu isso
uma vez" e "a solução está registrada e qualquer setor acha".
