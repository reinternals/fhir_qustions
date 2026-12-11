# Decks do Anki — FHIR Foundational Implementer

| Deck no Anki | Pacote (desktop e celular) | Texto (só desktop) | Cartões |
|---|---|---|---:|
| FHIR Foundational Implementer (PT-BR) | [fhir_deck_pt.apkg](fhir_deck_pt.apkg) | [fhir_deck_pt.txt](fhir_deck_pt.txt) | 250 |
| FHIR Foundational Implementer (EN) | [fhir_deck_en.apkg](fhir_deck_en.apkg) | [fhir_deck_en.txt](fhir_deck_en.txt) | 250 |
| FHIR R4 Recursos - Scope and Usage (PT-BR) | [fhir_recursos_pt.apkg](fhir_recursos_pt.apkg) | [fhir_recursos_pt.txt](fhir_recursos_pt.txt) | 279 |

## Deck de recursos (Scope and Usage)

Gerado a partir de [recursos_fhir_r4_scope_and_usage.md](../recursos_fhir_r4_scope_and_usage.md), com os 146 recursos do FHIR R4. Há dois tipos de cartão:

- **Nome → escopo** (146 cartões, tag `FHIR::Recursos::nome_para_escopo`): a frente mostra o recurso, com grupo, categoria e maturidade; o verso traz o Scope and Usage completo em PT-BR e o link da página R4.
- **Escopo → nome** (133 cartões, tag `FHIR::Recursos::escopo_para_nome`): a frente mostra o primeiro parágrafo descritivo do recurso com o nome escondido (`[ ? ]`), e você responde qual é o recurso. Os 13 recursos que não têm texto descritivo na R4 só têm o cartão nome → escopo.

As tags `FHIR::Recursos::<Grupo>::<Categoria>` (por exemplo `FHIR::Recursos::Clinical::Medications`) e `FHIR::Maturidade::N` permitem estudar por assunto ou só os recursos normativos. Para regenerar: `python anki/build_resources_deck.py`.

## Decks de questões

Cada cartão é uma questão dos bancos:

| Questões | Origem | Tag |
|---|---|---|
| 1–100 | [question_bank.md](../question_bank.md), partes 1 e 2 | `FHIR::Part1`, `FHIR::Part2` |
| 101–150 | [question_bank.md](../question_bank.md), parte 3 | `FHIR::Part3` |
| 151–200 | [question_bank_server.md](../question_bank_server.md) (servidor FHIR) | `FHIR::Part4` |
| 201–250 | [question_bank_terminology.md](../question_bank_terminology.md) (terminologia e perfis) | `FHIR::Part5` |

- **Frente:** número da questão, bloco, enunciado e as alternativas A–D.
- **Verso:** a letra correta, o texto da alternativa, a justificativa e o link da especificação R4.
- **Tags:** a parte e o bloco, por exemplo `FHIR::Part5::5E`. Para estudar só um assunto, crie um deck filtrado com a busca `tag:FHIR::Part5::5E`.

## Como importar no celular

Use o arquivo **`.apkg`**.

**Android (AnkiDroid)**
1. No celular, abra a página do arquivo no GitHub (por exemplo `anki/fhir_deck_pt.apkg`) e toque em **Download** (ou em "View raw").
2. Abra o arquivo baixado e escolha **AnkiDroid**. Outra forma: no AnkiDroid, menu **⋮ → Importar** e selecione o arquivo.

**iPhone/iPad (AnkiMobile)**
1. Baixe o `.apkg` pelo Safari (página do arquivo no GitHub → **Download**).
2. Toque no arquivo baixado → **Compartilhar** → **AnkiMobile** (ou abra no app Arquivos e escolha AnkiMobile).

**Alternativa para qualquer celular:** importe no Anki do computador e sincronize com o AnkiWeb (botão **Sincronizar**, com a mesma conta no computador e no celular).

## Como importar no computador

1. **Arquivo → Importar** e escolha o `.apkg` (ou o `.txt`).
2. Com o `.txt`, confira na tela de importação: separador **Tab**, **Permitir HTML** marcado, tipo de nota **Básico**. Esses valores vêm do cabeçalho do arquivo.

Cada cartão tem um identificador fixo (por exemplo `fhir-pt-q012`). Ao importar uma versão nova depois de uma correção, o Anki atualiza os cartões que já existem em vez de duplicá-los, e o histórico de revisão é mantido. Use sempre o mesmo formato (só `.apkg` ou só `.txt`) para o mesmo deck.

## Como gerar de novo

Depois de alterar qualquer banco de questões ou gabarito, na raiz do repositório:

```
python anki/build_anki.py
```

O script usa apenas a biblioteca padrão do Python e gera o `.apkg` e o `.txt` dos dois idiomas. Ele confere se toda questão tem 4 alternativas e uma resposta, e para com uma mensagem de erro se algo estiver faltando.
