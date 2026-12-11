# Dicas para entender o inglês do question_bank.md

Guia de apoio para ler as questões de [question_bank.md](question_bank.md), [question_bank_server.md](question_bank_server.md) e [question_bank_terminology.md](question_bank_terminology.md) (e as da prova real) sem perder tempo com o idioma.

Traduções: [question_bank_pt.md](question_bank_pt.md), [question_bank_answers_pt.md](question_bank_answers_pt.md), [question_bank_server_pt.md](question_bank_server_pt.md), [question_bank_server_answers_pt.md](question_bank_server_answers_pt.md), [question_bank_terminology_pt.md](question_bank_terminology_pt.md) e [question_bank_terminology_answers_pt.md](question_bank_terminology_answers_pt.md).

---

## 1. Estratégia de leitura (1,8 min por questão)

1. **Leia a última frase primeiro.** É ela que diz o que se pede: *"Which resource..."*, *"What is the corrective action?"*, *"Which status code..."*. Depois leia o cenário procurando só o que importa para essa pergunta.
2. **Sublinhe mentalmente as palavras de restrição** (seção 2): *NOT, best, first, only, both, most likely*.
3. **Não traduza palavra por palavra.** Identifique: *quem* faz (paciente, médico, servidor, cliente), *o quê* (pede, registra, envia, rejeita) e *quando* (antes/depois, já aconteceu ou vai acontecer).
4. **Nomes FHIR não se traduzem.** `Observation`, `Task`, `Coverage` etc. aparecem em inglês na prova; associe cada um à definição em inglês da especificação, não a uma tradução.
5. Se uma palavra desconhecida não muda a resposta, **ignore-a** e siga.

---

## 2. Palavras que mudam a resposta

| Palavra | Significado | Onde aparece | Cuidado |
|---|---|---|---|
| **NOT** (em maiúsculas) | NÃO | Q24, Q26 | A pergunta pede a opção **errada**. Releia o enunciado antes de marcar. |
| **best** / **best fit** / **best represents** | melhor / mais adequado | Q2, Q9, Q40 | Mais de uma opção pode "funcionar"; escolha a mais correta pela especificação. |
| **first** | primeiro (passo) | Q61, Q115 | Pede a **ordem**: o que se faz antes de tudo. |
| **most likely** | mais provável | Q86, Q94 | Escolha a causa mais comum, não uma possível. |
| **only** | apenas, somente | Q59, Q123, Q132, Q137 | Restringe o resultado. *"only the most recent"* = só o mais recente. |
| **both ... and** | tanto ... quanto / ambos | Q50, Q20 | *"both Ana AND Maria"* = as duas condições juntas. |
| **either ... or** | um ou outro | Q113 | *"If either one fails"* = se qualquer um dos dois falhar. |
| **neither ... nor** | nem ... nem | Q10, Q113 | *"neither a patient nor a healthcare professional"* = não é paciente e não é profissional. |
| **at least one** | pelo menos um | Q33, Q54 | Mínimo de 1. |
| **at most** | no máximo | — | Máximo. |
| **whether ... or not** | quer ... quer não / se ... ou não | Q98 (gabarito) | *"whether or not the resource is valid"* = seja válido ou não. |
| **unless** | a menos que | — | Condição negativa: "se não". |
| **as long as** | desde que | Q34-B, Q123-B | Introduz uma condição; muitas vezes é a parte falsa da opção. |
| **instead (of)** | em vez de | Q88, Q84 (gabarito) | *"ask for an error instead"* = pedir um erro em vez disso. |
| **otherwise** | caso contrário / de outra forma | Q17-B | *"or otherwise make sure"* = ou de algum outro modo garantir. |
| **even if / even though** | mesmo que / embora | Q35-C, Q65 (gabarito) | Opção com *"even though it does not apply"* costuma ser a errada. |
| **any** | qualquer | Q45-A, Q124-D | Opções com *"any"*, *"always"*, *"never"* costumam ser absolutas demais. |
| **whenever** | sempre que | Q42-A, Q42-D | Idem: generalização, desconfie. |

**Dica:** nas alternativas, palavras absolutas (*always, never, any, all, only, must*) tornam a frase fácil de ser falsa. Não é regra, mas é um bom sinal de alerta.

---

## 3. Palavras normativas da especificação (SHALL, SHOULD, MAY)

As citações do gabarito usam a linguagem formal do FHIR. Elas têm sentido preciso:

| Termo | Significado | Força |
|---|---|---|
| **SHALL** | deve (obrigatório) | Regra. Violar = erro. |
| **SHALL NOT** | não deve / é proibido | Proibição. |
| **SHOULD** | deveria (recomendado) | Boa prática; pode haver exceção justificada. |
| **SHOULD NOT** | não deveria | Desaconselhado. |
| **MAY** | pode (opcional) | Permitido, não exigido. |

Exemplo (Q42): containment *"SHOULD NOT be done when the content can be identified properly"* → não é proibido, mas é desaconselhado.

---

## 4. Padrões de pergunta mais comuns

| Padrão em inglês | O que se pede |
|---|---|
| *Which resource represents / records / is intended for ...?* | Escolher o recurso FHIR para o caso. |
| *Which statement is correct?* | Só uma afirmação é verdadeira; as outras têm um detalhe falso. |
| *Which of the following is NOT ...?* | Achar a única opção inválida. |
| *What is the corrective action?* | Como **consertar** o erro mostrado. |
| *What does this mean?* | Interpretar um código, flag, cabeçalho ou resultado. |
| *Which request returns / does this?* | Escolher a URL de busca/interação correta. |
| *Which status code should it expect? / What does the server return?* | Escolher o código HTTP. |
| *How should ... be populated?* | Quais elementos preencher e quais omitir. |
| *Where can a client find out ...? / Where is this defined?* | Onde está a informação (CapabilityStatement, IG etc.). |
| *What should the client/implementer do?* | Próximo passo correto. |

---

## 5. Falsos cognatos e palavras que confundem

| Inglês | Significa | NÃO significa |
|---|---|---|
| **actual** (Q112) | real, que de fato aconteceu | atual (= *current*) |
| **actually** | na verdade, de fato | atualmente |
| **eventually** | por fim, mais cedo ou mais tarde | eventualmente (= *occasionally*) |
| **assess** (Q5) | avaliar | acessar (= *access*) |
| **order** (Q1) | pedido, solicitação médica (ex.: pedido de exame) | ordem (só às vezes) |
| **record** (Q2, Q3) | registrar (verbo) / registro (substantivo) | gravar áudio |
| **chart** (Q6) | prontuário do paciente | gráfico (nesse contexto) |
| **issue** (Q71–Q78) | problema/apontamento (OperationOutcome) | emissão / edição |
| **issued** (Q46) | emitido (ex.: MRN emitido pelo hospital) | — |
| **discharge** (Q12, Q101) | alta hospitalar | descarga |
| **admitted** (Q102) | internado | admitido (no sentido de "aceito") |
| **intake form** (Q107) | formulário de admissão/triagem | — |
| **fulfilment / fulfil** (Q7, Q13) | atendimento, cumprimento (de um pedido) | — |
| **engagement** (Q8) | vínculo de trabalho/atuação | noivado |
| **provider** | prestador de serviço de saúde | provedor de internet |
| **plan** (Q109) | plano de saúde (insurance plan) | — |
| **claim** (Q100, Q109) | afirmação/alegação (Q100) **ou** pedido de reembolso (Q109) | — |
| **conformance / conformant** | conformidade / em conformidade | — |
| **suitable / appropriate** | adequado | — |
| **on demand** (Q105) | sob demanda, quando necessário | — |
| **feed** (Q5) | fluxo/integração de dados (ex.: *HL7 v2 feed*) | alimentar |
| **engine** (Q5) | motor/software (*integration engine*) | — |
| **stem** (gabarito Q141) | enunciado da questão | caule |
| **realm** (Q116) | domínio/jurisdição (ex.: US realm = EUA) | reino |
| **panel** (Q4, Q122) | painel de exames (conjunto de testes) | — |
| **attested** (Q101) | atestado/validado pelo autor | — |
| **pull / push** (Q103) | buscar / enviar ativamente | — |
| **poll** (Q103, Q150) | consultar periodicamente | pesquisa de opinião |
| **legacy** | sistema antigo | herança |

---

## 6. Vocabulário clínico das questões

| Inglês | Português | Questão |
|---|---|---|
| complete blood count (CBC) | hemograma completo | Q1 |
| medication reconciliation | conciliação medicamentosa | Q2 |
| over-the-counter (OTC) | sem receita / venda livre | Q2 |
| prescription | receita, prescrição | Q2 |
| inpatient / outpatient | paciente internado / ambulatorial | Q3 |
| hematology panel | painel de hematologia | Q4 |
| pathologist | patologista | Q4 |
| myocardial infarction | infarto do miocárdio | Q9 |
| pediatric patient | paciente pediátrico | Q10 |
| general practitioner (GP) | clínico geral | Q8 |
| discharge summary | resumo de alta | Q12, Q101 |
| scanned | digitalizado | Q12 |
| specimen | amostra (biológica) | Q22 |
| unsatisfactory | inadequada, insatisfatória | Q22 |
| blood pressure, systolic / diastolic | pressão arterial, sistólica / diastólica | Q23, Q122 |
| body weight | peso corporal | Q40 |
| heart rate | frequência cardíaca | Q48, Q125 |
| glucose | glicose | Q60 |
| place of birth | local de nascimento | Q61 |
| admission | internação | Q102 |
| visit | consulta, atendimento | Q106, Q112 |
| triage | triagem | Q111 |
| headache | dor de cabeça | Q111 |
| wrong dose | dose errada | Q110 |
| injury | lesão | Q110 |
| HbA1c | hemoglobina glicada | Q114 |
| care team | equipe de cuidado | Q114 |
| cancer center / oncology | centro oncológico / oncologia | Q119 |
| insurance | seguro / plano de saúde | Q109 |
| billing | faturamento | Q109 |
| researchers | pesquisadores | Q108 |
| disclosed | divulgado, compartilhado | Q108 |

**Siglas:** MRN = *Medical Record Number* (número do prontuário); EHR = *Electronic Health Record* (prontuário eletrônico); OTC = *over-the-counter*; GP = *general practitioner*.

---

## 7. Vocabulário técnico (FHIR, API, validação)

| Inglês | Português |
|---|---|
| element / resource / instance | elemento / recurso / instância |
| cardinality | cardinalidade (0..1, 1..*, ...) |
| optional / mandatory / required | opcional / obrigatório |
| may repeat | pode repetir |
| summary set | conjunto de resumo (`Σ`) |
| modifier element | elemento modificador (`?!`) |
| must support | deve ser suportado (`S`) |
| constraint / invariant | restrição / invariante (regra de validação) |
| binding (required / extensible / preferred / example) | vínculo com terminologia (força do binding) |
| value set / code system | conjunto de valores / sistema de códigos |
| profile / constrain | perfil / restringir |
| to conform / conformant | estar em conformidade / conforme |
| contained resource | recurso contido |
| business identifier / logical id | identificador de negócio / id lógico |
| search parameter / modifier / prefix | parâmetro de busca / modificador / prefixo |
| chaining / reverse chaining | encadeamento / encadeamento reverso |
| match / matching | corresponder / que corresponde (resultado de busca) |
| entry / entries | entrada(s) do Bundle |
| page / paging | página / paginação |
| well-formed | bem formado (sintaxe correta) |
| parse / parsed | interpretar / interpretado (ler a sintaxe) |
| reject / rejected | rejeitar / rejeitado |
| corrective action | ação corretiva |
| severity | severidade (fatal, error, warning, information) |
| deprecated | obsoleto, descontinuado |
| commit / committed | gravar definitivamente / gravado |
| request / response | requisição / resposta |
| header / body / payload | cabeçalho / corpo / conteúdo |
| kick-off request | requisição inicial (padrão assíncrono) |
| endpoint / base URL | ponto de acesso / URL base |
| authenticate / authorize | autenticar (quem é) / autorizar (o que pode) |
| scope / permission | escopo / permissão |
| on the server / server-side | no servidor |
| client-defined ids | ids definidos pelo cliente |
| referential integrity | integridade referencial |
| bulk export | exportação em massa |
| exchange paradigm | paradigma de troca (REST, messaging, documents, services) |

---

## 8. Estruturas gramaticais que aparecem muito

### Voz passiva (*is/was + particípio*)
Indica o que acontece com algo, sem dizer quem fez.
- *"500 mg of amoxicillin **was given** to an inpatient"* (Q3) = foi administrado.
- *"a Patient resource **was created** from an external HL7 v2 feed"* (Q5) = foi criado.
- *"the delete **was queued**"* (Q143-B) = foi colocado na fila.

### Orações com *which / that / whose / who*
Descrevem o substantivo anterior. Leia como "que" / "cujo".
- *"the Observations **whose** subject is a Patient named peter"* (Q53) = cujo subject é...
- *"Patients **that** have at least one Observation"* (Q54) = que têm...
- *"which integration engine transformed it"* (Q5) = qual motor de integração o transformou.

### Condicionais *if / when*
- *"If either one fails, neither may be stored"* (Q113) = se qualquer um falhar, nenhum pode ser gravado.
- *"when it tries to create an Observation"* (Q86) = quando tenta criar.

### Tempo verbal = momento clínico
Ajuda a escolher entre recursos de **pedido** e de **evento**:
- *"orders"*, *"books a visit for next week"* → futuro / intenção → ServiceRequest, MedicationRequest, Appointment.
- *"was given"*, *"took place"*, *"had a myocardial infarction"* → já aconteceu → MedicationAdministration, Encounter, FamilyMemberHistory.
- *"take ... every day"* (presente habitual, Q2) → uso contínuo relatado → MedicationStatement.

### Phrasal verbs e expressões
| Expressão | Significado |
|---|---|
| find out | descobrir |
| point to | apontar para (referência) |
| carry (information) | levar, conter |
| look for | procurar |
| take place | acontecer, ocorrer |
| set (a flag) | definir, marcar |
| draw from (a value set) | tirar códigos de |
| send back | devolver |
| look unfiltered | parecer não filtrado |
| on or after | em ou depois de (≥) |
| below / above | abaixo de / acima de |
| greater than / less than | maior que / menor que |
| between X and Y | entre X e Y |

---

## 9. Comparações sutis frequentes

| Par | Diferença em uma frase |
|---|---|
| **request** vs **event** | pedido de algo (vai acontecer) vs registro do que aconteceu |
| **order** vs **dispense** vs **administer** | prescrever vs entregar o medicamento vs aplicar no paciente |
| **appointment** vs **encounter** | marcação vs atendimento que de fato aconteceu |
| **log** (AuditEvent) vs **origin** (Provenance) | quem acessou/usou vs de onde veio o dado |
| **authentication** (401) vs **authorization** (403) | quem você é vs o que você pode fazer |
| **not found** (404) vs **gone** (410) | nunca existiu / não reconhecido vs existia e foi excluído |
| **batch** vs **transaction** | entradas independentes vs tudo ou nada |
| **include** vs **revinclude** | o que os resultados referenciam vs o que referencia os resultados |
| **comma** (`,`) vs **ampersand** (`&`) | OU vs E |
| **warning** vs **error** | recomendação vs falha que exige correção |

---

## 10. Vocabulário das questões sobre o servidor (Q151–Q200)

| Inglês | Português | Questão |
|---|---|---|
| running (server) | em execução | Q151 |
| at once | de uma só vez | Q152 |
| version-aware update | update que leva a versão em conta | Q153 |
| client-defined id | id definido pelo cliente | Q154 |
| accept (a request) | aceitar | Q156 |
| integrity / resolved | integridade / resolvida (referência que leva a um recurso existente) | Q157 |
| handle (resources) | manipular, tratar | Q159 |
| assign / assigned | atribuir / atribuído (id dado pelo servidor) | Q161, Q178 |
| populate | preencher | Q162 |
| selective enough | seletivo o suficiente | Q164 |
| has no effect | não tem efeito | Q165 |
| brought back to life | trazido de volta à vida (recurso reativado) | Q167 |
| intermediate versions | versões intermediárias | Q169 |
| merge | mesclar, juntar | Q172 |
| no longer | não ... mais | Q172 |
| succeed / succeeds | ter sucesso | Q175, Q180 |
| in the same order | na mesma ordem | Q180 |
| the last one wins | o último prevalece | Q181 |
| depend on each other | depender um do outro | Q182 |
| invoke / invocation | chamar / chamada (de uma operação) | Q183 |
| drop-down list | lista suspensa | Q186 |
| belong to | pertencer a | Q187 |
| security label | rótulo de segurança | Q189, Q198 |
| override | sobrepor, substituir (um valor padrão) | Q190 |
| left out | deixado de fora | Q192 |
| basis (of an update) | base (de um update) | Q192 |
| access token / bearer | token de acesso / portador | Q194 |
| in context | em contexto (paciente selecionado no app) | Q195 |
| origin | origem (esquema + domínio + porta de um site) | Q197 |
| estimate / exact | estimativa / exato | Q199 |
| manufacture / manufacturer | fabricar / fabricante | Q200 |

**Nomes de cabeçalhos HTTP** não se traduzem; leia como nomes próprios: `If-Match` ("se corresponder"), `If-None-Match` ("se nenhum corresponder"), `If-Modified-Since` ("se modificado desde"), `If-None-Exist` ("se não existir"), `Last-Modified` ("última modificação"), `Prefer` ("prefere").

---

## 11. Vocabulário das questões de terminologia e perfis (Q201–Q250)

| Inglês | Português | Questão |
|---|---|---|
| declare the existence of | declarar a existência de | Q201 |
| descendants / is subsumed by | descendentes / é subsumido por (está abaixo na hierarquia) | Q204, Q224 |
| take precedence | prevalecer, ter prioridade | Q205 |
| top-level codes | códigos de nível mais alto | Q206 |
| edition / release | edição / versão lançada | Q208 |
| pick list | lista de opções para escolher | Q209 |
| supplement | complemento, suplemento | Q211 |
| namespace | espaço de nomes | Q212 |
| encouraged / required to | incentivado / obrigado a | Q213 |
| strongest / weakest | mais forte / mais fraco | Q214 |
| suitable for | adequado para | Q216 |
| subset | subconjunto | Q217, Q233 |
| as seen, selected or said | como foi visto, selecionado ou dito | Q220 |
| type-ahead | autocompletar | Q223 |
| derive from / derivation | derivar de / derivação | Q229, Q230 |
| differential / snapshot | diferencial (só as mudanças) / retrato completo | Q231 |
| narrow / restrict | estreitar / restringir | Q233, Q234 |
| pattern / fixed | padrão (pode ter mais) / fixo (exatamente igual) | Q235 |
| slice / slicing / discriminator | fatia / fatiamento / discriminador | Q239–Q243 |
| told apart | diferenciados, distinguidos | Q240 |
| sub-extension | subextensão | Q247 |
| package / dependencies | pacote / dependências | Q250 |

---

## 12. Exemplo de leitura comentada

> **Q86.** A client that authenticated successfully receives 403 Forbidden when it tries to create an Observation. What is the most likely cause?

- *"A client that authenticated successfully"* → o cliente **já se autenticou** (então não é problema de login).
- *"receives 403 Forbidden"* → recebe 403 (proibido).
- *"when it tries to create"* → ao tentar criar.
- *"most likely cause"* → a causa **mais provável**.
- Conclusão: autenticado, mas proibido → falta permissão/escopo → **B**.

> **Q24.** Which change is **NOT** allowed when a profile constrains a base resource?

- *"is NOT allowed"* → procure a mudança **proibida**.
- *"constrains"* → restringe (perfis só podem restringir).
- Tornar obrigatório em opcional (1..1 → 0..1) **afrouxa** a regra → **C**.
