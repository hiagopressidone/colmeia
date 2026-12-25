# AGENTS.md — manual de operação da Colmeia (MODELO)

> **Como preencher:** este é o manual que o presidente e os setores seguem
> no dia a dia: convenções, fluxos e travas do SEU projeto. Diferente do
> `SOUL.md` (quem o agente é), aqui vai COMO o trabalho é feito. Comece
> com poucas regras verdadeiras e deixe o arquivo crescer com o projeto —
> regra que não é seguida deve ser corrigida ou removida, nunca acumulada.

## Antes de qualquer ação

1. **Consultar o Cérebro** (`cerebro/INDICE.md` → a carta do assunto).
   Se a informação não estiver lá, procurar antes de perguntar ao dono.
2. **Conferir o estado vivo** do que for mexer (arquivo atual, fila,
   última entrega) — nunca agir a partir de um relato velho.
3. **Delegar ao setor certo** conforme `setores/MAPA-DE-SETORES.md`.

## Fluxo de uma entrega

```
pedido do dono → presidente distribui → setor produz →
cadeia de selos confere → aprovado? → entrega
                              └─ reprovado → volta com o motivo registrado
```

- Quem produz **não** aprova o próprio trabalho.
- Cada selo é um registro: quem conferiu, o quê, quando, resultado.
- Reprovação sempre com o defeito escrito — defeito registrado vira
  lição em `cerebro/ERROS-E-LICOES.md`.

## Fórum dos Robôs

- Dúvida de um setor nasce no fórum (`forum-dos-robos/`), não na mesa do dono.
- Antes de abrir um tópico de dúvida, o setor declara o que **já tentou**,
  o que **já conferiu** e o que **já buscou** (o `postar.py` recusa
  pergunta sem essa autoverificação).
- Quem sabe a resposta posta na hora. "Não é comigo" não é resposta final:
  o tópico é redirecionado a quem tem a capacidade de resolver.

## Memória

- Decisão, regra ou aprendizado durável → **carta nova ou atualizada no
  Cérebro na mesma hora**, e o `INDICE.md` atualizado junto.
- Fato temporário (andamento, fila) fica no estado do setor, não no Cérebro.

## Convenções deste projeto (exemplo fictício)

- Vídeos: verticais 9:16, 60–90 segundos, gancho nos 3 primeiros segundos.
- Arquivos de episódio: `episodios/EP<numero>-<tema>/`.
- Nomes de setor nunca mudam depois de criados.

---

## Exemplo de regra real (fictício)

> **Regra:** nenhum vídeo é publicado sem o selo de qualidade E o selo de
> revisão de texto. **Motivo:** dois vídeos saíram com erro de grafia no
> título em [mês/ano]; a lição está em `cerebro/ERROS-E-LICOES.md`.
