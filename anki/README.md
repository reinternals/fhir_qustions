# Decks do Anki — FHIR Foundational Implementer

| Arquivo | Deck no Anki | Cartões |
|---|---|---:|
| [fhir_deck_pt.txt](fhir_deck_pt.txt) | FHIR Foundational Implementer (PT-BR) | 200 |
| [fhir_deck_en.txt](fhir_deck_en.txt) | FHIR Foundational Implementer (EN) | 200 |

Cada cartão é uma questão dos bancos: Q1–150 de [question_bank.md](../question_bank.md) e Q151–200 de [question_bank_server.md](../question_bank_server.md).

- **Frente:** número da questão, bloco, enunciado e as alternativas A–D.
- **Verso:** a letra correta, o texto da alternativa, a justificativa e o link da especificação R4.
- **Tags:** `FHIR::Part1` a `FHIR::Part4` e o bloco, por exemplo `FHIR::Part2::2A`. Use-as para estudar só um assunto (no navegador do Anki, clique na tag ou crie um deck filtrado com `tag:FHIR::Part2::2A`).

## Como importar

Funciona no Anki 2.1.55 ou mais novo (desktop).

1. Abra o Anki e clique em **Arquivo → Importar** (*File → Import*).
2. Escolha `fhir_deck_pt.txt` (ou `fhir_deck_en.txt`).
3. Confira se a tela de importação mostra: separador **Tab**, **Permitir HTML** marcado, tipo de nota **Básico**, e o deck com o nome da tabela acima. Esses valores vêm do cabeçalho do arquivo.
4. Clique em **Importar**. Repita para o outro arquivo.

Cada cartão tem um identificador fixo (por exemplo `fhir-pt-q012`). Se você importar de novo depois de uma correção, o Anki atualiza os cartões existentes em vez de duplicar, e o seu histórico de revisão é mantido.

## Como gerar de novo

Depois de alterar qualquer banco de questões ou gabarito, na raiz do repositório:

```
python anki/build_anki.py
```

O script não usa bibliotecas externas. Ele confere se toda questão tem 4 alternativas e uma resposta, e para com uma mensagem de erro se algo estiver faltando.
