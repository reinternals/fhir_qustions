# Gabarito — Banco de Questões de Reforço HL7 FHIR Foundational Implementer (tradução PT-BR)

Questões: [question_bank_pt.md](question_bank_pt.md) (tradução) e [question_bank.md](question_bank.md) (original). Original em inglês: [question_bank_answers.md](question_bank_answers.md). Todas as referências são do FHIR R4 (`https://hl7.org/fhir/R4/`).

> Nomes de recursos, elementos, códigos, URLs, cabeçalhos HTTP e nomes de status (ex.: `400 Bad Request`) foram mantidos em inglês, porque é assim que aparecem na prova e na especificação. As citações da especificação foram traduzidas; o termo original aparece entre parênteses quando ajuda a reconhecê-lo na prova.

## Gabarito rápido

| Q | R | Q | R | Q | R | Q | R | Q | R |
|--:|:-:|--:|:-:|--:|:-:|--:|:-:|--:|:-:|
| 1 | C | 21 | B | 41 | B | 61 | D | 81 | C |
| 2 | D | 22 | A | 42 | C | 62 | B | 82 | B |
| 3 | A | 23 | B | 43 | D | 63 | C | 83 | D |
| 4 | B | 24 | C | 44 | C | 64 | A | 84 | A |
| 5 | D | 25 | C | 45 | B | 65 | B | 85 | C |
| 6 | A | 26 | D | 46 | C | 66 | C | 86 | B |
| 7 | C | 27 | B | 47 | A | 67 | A | 87 | D |
| 8 | B | 28 | D | 48 | D | 68 | D | 88 | B |
| 9 | D | 29 | B | 49 | B | 69 | B | 89 | C |
| 10 | C | 30 | A | 50 | C | 70 | C | 90 | D |
| 11 | A | 31 | C | 51 | A | 71 | B | 91 | A |
| 12 | D | 32 | D | 52 | D | 72 | D | 92 | C |
| 13 | B | 33 | B | 53 | B | 73 | C | 93 | B |
| 14 | B | 34 | C | 54 | C | 74 | A | 94 | D |
| 15 | C | 35 | A | 55 | D | 75 | B | 95 | B |
| 16 | D | 36 | D | 56 | A | 76 | D | 96 | C |
| 17 | B | 37 | A | 57 | B | 77 | B | 97 | A |
| 18 | C | 38 | B | 58 | C | 78 | C | 98 | D |
| 19 | A | 39 | C | 59 | B | 79 | D | 99 | B |
| 20 | D | 40 | D | 60 | A | 80 | A | 100 | C |

Parte 3 (prática extra):

| Q | R | Q | R | Q | R | Q | R | Q | R |
|--:|:-:|--:|:-:|--:|:-:|--:|:-:|--:|:-:|
| 101 | C | 111 | B | 121 | D | 131 | B | 141 | C |
| 102 | A | 112 | C | 122 | B | 132 | C | 142 | B |
| 103 | D | 113 | B | 123 | C | 133 | A | 143 | D |
| 104 | B | 114 | A | 124 | B | 134 | D | 144 | A |
| 105 | A | 115 | A | 125 | D | 135 | B | 145 | C |
| 106 | D | 116 | C | 126 | A | 136 | C | 146 | B |
| 107 | B | 117 | D | 127 | B | 137 | A | 147 | D |
| 108 | C | 118 | B | 128 | C | 138 | B | 148 | A |
| 109 | A | 119 | C | 129 | D | 139 | D | 149 | C |
| 110 | D | 120 | A | 130 | A | 140 | A | 150 | B |

**Pontuação por competência** (para saber o que estudar em seguida):

| Bloco | Questões | Competência no guia de estudo |
|-------|----------|-------------------------------|
| 1A | 1–13 | Selecionar recursos com base em um caso de uso |
| 1B | 14–30 | Determinar a adequação de um elemento (cardinalidade, flags, tipos de dados) |
| 1C | 31–40 | Interpretar requisitos de terminologia de um elemento |
| 1D | 41–45 | Determinar o mecanismo de referência correto |
| 1E | 46–60 | Determinar a capacidade de busca dos recursos |
| 1F | 61–64 | Selecionar uma extensão adequada |
| 2A | 65–79 | Solucionar erros de validação |
| 2B | 80–95 | Solucionar erros de servidor da API REST |
| 2C | 96–100 | Aplicar regras de perfil para validar uma instância de recurso |
| 3A | 101–114 | Paradigmas de troca e recursos para um caso de uso |
| 3B | 115–124 | Entender guias de implementação (escolher guia e perfis) |
| 3C | 125–137 | Usar parâmetros de busca dos recursos |
| 3D | 138–150 | Interpretar respostas da API (códigos de status, cabeçalhos, Bundles) |

---

## Parte 1 — Modelo e Estrutura de Recursos

### 1A. Selecionar recursos

**Q1 — C.** ServiceRequest é "um registro de uma solicitação de serviço, como investigações diagnósticas, tratamentos ou operações a serem realizadas". DiagnosticReport e Observation são os resultados; Task acompanha o trabalho. [servicerequest](https://hl7.org/fhir/R4/servicerequest.html)

**Q2 — D.** MedicationStatement é "um registro de um medicamento que está sendo consumido por um paciente"; a fonte pode ser o próprio paciente, e cobre medicamentos sem prescrição. As outras três se referem a eventos específicos (prescrição, dispensação, administração). [medicationstatement](https://hl7.org/fhir/R4/medicationstatement.html)

**Q3 — A.** MedicationAdministration "descreve o evento de um paciente consumir ou receber de outra forma a administração de um medicamento". [medicationadministration](https://hl7.org/fhir/R4/medicationadministration.html)

**Q4 — B.** DiagnosticReport tem `result` (referências a Observations), `conclusion` e `presentedForm` (Attachment com o laudo tal como foi emitido). [diagnosticreport](https://hl7.org/fhir/R4/diagnosticreport.html)

**Q5 — D.** Provenance "rastreia informações sobre a atividade que criou, revisou, excluiu ou assinou uma versão de um recurso" e é a base para "avaliar a autenticidade, permitindo a confiança". [provenance](https://hl7.org/fhir/R4/provenance.html)

**Q6 — A.** AuditEvent é "um registro de um evento feito para fins de manutenção de um log de segurança". Ele é criado à medida que ocorrem eventos como leitura/consulta. Provenance trata da origem do conteúdo, não do seu uso. [auditevent](https://hl7.org/fhir/R4/auditevent.html)

**Q7 — C.** Task "descreve uma atividade que pode ser realizada e acompanha o estado de conclusão dessa atividade". `Task.focus`/`basedOn` apontam para a solicitação, `Task.owner` é o responsável, e `Task.status` passa por requested, accepted, in-progress, completed. [task](https://hl7.org/fhir/R4/task.html)

**Q8 — B.** PractitionerRole é "um conjunto específico de papéis/locais/especialidades/serviços que um profissional pode exercer em uma organização". Um Practitioner, dois PractitionerRoles. [practitionerrole](https://hl7.org/fhir/R4/practitionerrole.html)

**Q9 — D.** FamilyMemberHistory registra "condições de saúde significativas de uma pessoa aparentada com o paciente". O subject de uma Condition seria o paciente, não o pai. [familymemberhistory](https://hl7.org/fhir/R4/familymemberhistory.html)

**Q10 — C.** `Observation.performer` permite Practitioner, PractitionerRole, Organization, CareTeam, Patient e RelatedPerson. `Patient.contact` é um BackboneElement dentro de Patient e não pode ser alvo de uma referência. [observation](https://hl7.org/fhir/R4/observation.html), [relatedperson](https://hl7.org/fhir/R4/relatedperson.html)

**Q11 — A.** Slot é "um intervalo de tempo em uma agenda que pode estar disponível para marcação de consultas". Schedule é o contêiner dos slots; Appointment é o agendamento. [slot](https://hl7.org/fhir/R4/slot.html)

**Q12 — D.** DocumentReference é "uma referência a um documento de qualquer tipo" que "fornece metadados sobre o documento para que ele possa ser descoberto e gerenciado"; papel digitalizado e PDFs estão no escopo. Binary guarda apenas o conteúdo bruto. [documentreference](https://hl7.org/fhir/R4/documentreference.html)

**Q13 — B.** MedicationRequest é uma solicitação (request); MedicationDispense (e MedicationAdministration) são eventos que a cumprem. Nas outras opções, o primeiro recurso não é uma solicitação. [workflow](https://hl7.org/fhir/R4/workflow.html)

### 1B. Elementos, cardinalidade e flags

**Q14 — B.** `0..*` significa mínimo 0 (opcional) e sem máximo (pode repetir). `Σ` significa que o elemento faz parte do conjunto de resumo (summary). [formats](https://hl7.org/fhir/R4/formats.html#table)

**Q15 — C.** `?!` = "Este elemento é um elemento modificador". `S` = must support (deve ser suportado), `Σ` = summary, `I` = define restrições ou é afetado por elas. [formats](https://hl7.org/fhir/R4/formats.html#table)

**Q16 — D.** Os elementos modificadores de Patient são `active`, `deceased[x]` e `link`. [patient](https://hl7.org/fhir/R4/patient.html)

**Q17 — B.** As implementações "DEVEM (SHALL) verificar a existência de modificadores" e, quando houver um nos dados que processam, devem entendê-lo, rejeitar a instância, tratar o conteúdo apenas para exibição, pedir que uma pessoa o verifique, ou carregar um aviso junto com os dados. Ignorá-lo silenciosamente nunca é permitido. Já uma extensão não modificadora desconhecida pode ser ignorada. [extensibility](https://hl7.org/fhir/R4/extensibility.html#modifierExtension)

**Q18 — C.** "Nenhum elemento é marcado como mustSupport=true na especificação base". Quando um perfil define essa flag, "ele DEVE (SHALL) também deixar claro exatamente que tipo de 'suporte' é exigido". [conformance-rules](https://hl7.org/fhir/R4/conformance-rules.html#mustSupport)

**Q19 — A.** No Observation base do R4, apenas `status` (1..1) e `code` (1..1) são obrigatórios. `subject` é 0..1. [observation](https://hl7.org/fhir/R4/observation.html)

**Q20 — D.** `value[x]` é um elemento de escolha (choice) com cardinalidade 0..1: aparece uma vez, e seu nome carrega o único tipo de dado usado (`valueQuantity` ou `valueString`). [formats](https://hl7.org/fhir/R4/formats.html#choice)

**Q21 — B.** `Patient.deceased[x]` permite boolean ou dateTime, então a propriedade JSON é `deceasedBoolean` ou `deceasedDateTime`. Não existe uma propriedade chamada apenas `deceased`, e "unknown" não é um dateTime válido. [patient](https://hl7.org/fhir/R4/patient.html)

**Q22 — A.** Restrição do Observation: "dataAbsentReason SÓ DEVE (SHALL only) estar presente se Observation.value[x] não estiver presente". [observation](https://hl7.org/fhir/R4/observation.html#invs)

**Q23 — B.** `Observation.component` (0..*, BackboneElement) guarda resultados componentes, cada um com seu próprio `code` (1..1) e `value[x]`. Pressão arterial é o exemplo padrão. [observation](https://hl7.org/fhir/R4/observation.html)

**Q24 — C.** Um perfil só pode restringir: "Perfis não podem quebrar as regras estabelecidas na especificação base". Passar de 1..1 na base para 0..1 não é permitido; de 0..* para 1..* ou 1..1, e de 0..1 para 0..0, são permitidos. [profiling](https://hl7.org/fhir/R4/profiling.html#cardinality)

**Q25 — C.** O tipo `id` é `[A-Za-z0-9\-\.]{1,64}`: letras, dígitos, hífen e ponto, no máximo 64 caracteres. Sublinhado (`_`) e `#` não são permitidos. [datatypes](https://hl7.org/fhir/R4/datatypes.html#id)

**Q26 — D.** dateTime permite YYYY, YYYY-MM, YYYY-MM-DD ou data e hora completas, mas "se horas e minutos forem especificados, um fuso horário DEVE (SHALL) ser preenchido". [datatypes](https://hl7.org/fhir/R4/datatypes.html#dateTime)

**Q27 — B.** Identificadores de negócio vão em `identifier` (system + value). `Resource.id` é o id lógico em um servidor, não um identificador de negócio. [resource](https://hl7.org/fhir/R4/resource.html#identifiers)

**Q28 — D.** `component` é um BackboneElement: um elemento definido dentro do recurso, com seus próprios filhos. BackboneElement tem tanto `extension` quanto `modifierExtension`. [backboneelement](https://hl7.org/fhir/R4/backboneelement.html)

**Q29 — B.** `Quantity.comparator` (`<`, `<=`, `>=`, `>`) é um modificador: "se o comparator for '<', então o valor real é < valor informado". [datatypes](https://hl7.org/fhir/R4/datatypes.html#Quantity)

**Q30 — A.** "O id lógico de um recurso muda conforme ele passa de servidor para servidor"; o identificador de negócio, no elemento `identifier`, permanece com a entidade. Em um mesmo servidor, o id nunca muda depois de atribuído. [resource](https://hl7.org/fhir/R4/resource.html#id)

### 1C. Terminologia

**Q31 — C.** `Patient.gender` é um `code` (uma string simples em JSON) com binding required para `male | female | other | unknown`. "F" não está no value set, e um `code` não é um objeto. [patient](https://hl7.org/fhir/R4/patient.html)

**Q32 — D.** CodeableConcept = zero ou mais Codings (cada um com system, code, display) mais `text`. [datatypes](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q33 — B.** Binding required em um CodeableConcept: "pelo menos um elemento Coding DEVE (SHALL) estar presente", "um dos valores de Coding DEVE (SHALL) ser do value set especificado", e o texto "não é um substituto aceitável para o código exigido". [terminologies](https://hl7.org/fhir/R4/terminologies.html#required)

**Q34 — C.** Extensible: o conceito "DEVE (SHALL) ser do value set especificado se algum dos códigos do value set puder se aplicar ao conceito que está sendo comunicado". Codings extras podem ser adicionados em um CodeableConcept. [terminologies](https://hl7.org/fhir/R4/terminologies.html#extensible)

**Q35 — A.** Extensible: "se não existir código aplicável no value set, código(s) alternativo(s) de fora do value set podem ser usados em seu lugar", e se nenhum código estiver disponível "pode-se usar apenas texto (em CodeableConcept.text)". [terminologies](https://hl7.org/fhir/R4/terminologies.html#extensible)

**Q36 — D.** Binding example: "Não se espera, nem sequer se incentiva, que as instâncias usem códigos do value set especificado." A opção B descreve algo mais próximo de um binding preferred. [terminologies](https://hl7.org/fhir/R4/terminologies.html#example)

**Q37 — A.** LOINC = `http://loinc.org`. Outros que vale memorizar: SNOMED CT = `http://snomed.info/sct`, UCUM = `http://unitsofmeasure.org`, RxNorm = `http://www.nlm.nih.gov/research/umls/rxnorm`. [terminologies-systems](https://hl7.org/fhir/R4/terminologies-systems.html)

**Q38 — B.** Um ValueSet "especifica um conjunto de códigos, definidos por sistemas de códigos, que podem ser usados em um contexto específico". O CodeSystem (SNOMED CT) é quem define os códigos. [terminologies](https://hl7.org/fhir/R4/terminologies.html)

**Q39 — C.** ConceptMap define mapeamentos entre conceitos de diferentes sistemas de códigos ou value sets; `$translate` o utiliza. [conceptmap](https://hl7.org/fhir/R4/conceptmap.html)

**Q40 — D.** Um Quantity é um objeto; `value` é um decimal (número JSON, sem aspas); `system` + `code` (UCUM) tornam a unidade computável. A não é um objeto, B não é computável, C coloca o número entre aspas e não tem unidade codificada. [datatypes](https://hl7.org/fhir/R4/datatypes.html#Quantity)

### 1D. Referências

**Q41 — B.** `Reference.identifier` é a "referência lógica, quando a referência literal não é conhecida". `Reference.reference` deve ser uma referência literal (URL relativa ou absoluta, ou `#id`). [references](https://hl7.org/fhir/R4/references.html#logical)

**Q42 — C.** A contenção (contained) serve para conteúdo que não pode ser identificado de forma independente; ela "NÃO DEVERIA (SHOULD NOT) ser feita quando o conteúdo puder ser identificado adequadamente". [references](https://hl7.org/fhir/R4/references.html#contained)

**Q43 — D.** "Referências internas a fragmentos (que começam com '#') se referem a recursos contidos." [references](https://hl7.org/fhir/R4/references.html#contained)

**Q44 — C.** Um recurso contido NÃO DEVE (SHALL NOT) conter recursos aninhados (dom-2), "DEVE (SHALL) ser referenciado a partir de outro ponto do recurso ou DEVE (SHALL) referenciar o recurso que o contém" (dom-3), NÃO DEVE ter meta.versionId nem meta.lastUpdated (dom-4), e não tem existência independente no servidor. [domainresource](https://hl7.org/fhir/R4/domainresource.html#invs)

**Q45 — B.** `Observation.subject` é `Reference(Patient | Group | Device | Location)`. Uma referência deve apontar para um dos tipos-alvo listados para o elemento. [observation](https://hl7.org/fhir/R4/observation.html)

### 1E. Busca

**Q46 — C.** `identifier` é um parâmetro do tipo token: `[parâmetro]=[system]|[code]`. `_id` e `[base]/Patient/12345` usam o id lógico, não o MRN. [search#token](https://hl7.org/fhir/R4/search.html#token)

**Q47 — A.** `_lastUpdated` (assim como `_id`, `_tag`, `_profile`, `_security`) se aplica a todos os recursos. Os demais são definidos por tipo de recurso. [search#all](https://hl7.org/fhir/R4/search.html#all)

**Q48 — D.** Parâmetros diferentes são combinados com `&` (E/AND). `patient` é um parâmetro do tipo reference e `code` um parâmetro token em Observation. [search](https://hl7.org/fhir/R4/search.html#combining)

**Q49 — B.** Uma vírgula separa valores alternativos de um mesmo parâmetro (OU/OR). [search](https://hl7.org/fhir/R4/search.html#combining)

**Q50 — C.** Repetir um parâmetro significa E (AND): "Se um parâmetro se repete ... isto corresponde a um paciente que" satisfaz ambos. [search](https://hl7.org/fhir/R4/search.html#combining)

**Q51 — A.** Os prefixos (`eq, ne, gt, lt, ge, le, sa, eb, ap`) vêm antes do valor: `birthdate=ge2000-01-01`. [search#prefix](https://hl7.org/fhir/R4/search.html#prefix)

**Q52 — D.** Busca padrão de string: o campo "é igual ao valor do parâmetro informado ou começa com ele", sem diferenciar maiúsculas/minúsculas nem acentos. "Johnson" exigiria `:contains`. [search#string](https://hl7.org/fhir/R4/search.html#string)

**Q53 — B.** Encadeamento (chaining): `subject:Patient.name=peter` (o tipo `:Patient` é necessário porque subject pode apontar para vários tipos). [search#chaining](https://hl7.org/fhir/R4/search.html#chaining)

**Q54 — C.** Encadeamento reverso: `_has:[recurso que referencia]:[seu parâmetro de referência]:[seu parâmetro]=valor`. [search#has](https://hl7.org/fhir/R4/search.html#has)

**Q55 — D.** `_include=[tipo de origem]:[parâmetro de busca de referência]` adiciona os recursos que os resultados referenciam. [search#include](https://hl7.org/fhir/R4/search.html#include)

**Q56 — A.** `_revinclude` adiciona os recursos que referenciam os resultados: `_revinclude=Provenance:target`. [search#revinclude](https://hl7.org/fhir/R4/search.html#revinclude)

**Q57 — B.** `CapabilityStatement.rest.resource.searchParam` lista os parâmetros de busca suportados para cada tipo de recurso. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q58 — C.** `[base]/Patient/[id]/$everything` retorna "todas as informações relacionadas ao" paciente (que o usuário pode acessar). [patient-operation-everything](https://hl7.org/fhir/R4/patient-operation-everything.html)

**Q59 — B.** `[base]/Observation/$lastn` retorna as observações mais recentes agrupadas por código; sem `max`, "apenas a Observation mais recente de cada grupo é retornada". A opção A retorna uma observação por página no total, não uma por código. [observation-operation-lastn](https://hl7.org/fhir/R4/observation-operation-lastn.html)

**Q60 — A.** Busca por quantity: `[parâmetro]=[prefixo][número]|[system]|[code]`. [search#quantity](https://hl7.org/fhir/R4/search.html#quantity)

### 1F. Extensões

**Q61 — D.** Primeiro verifique se uma extensão existente atende à necessidade (aqui, `patient-birthPlace`) e depois compare seu tipo de dado com os dados. Defina uma nova extensão somente se nenhuma servir. [extensibility](https://hl7.org/fhir/R4/extensibility.html), [registro de extensões](https://hl7.org/fhir/R4/extensibility-registry.html)

**Q62 — B.** `Extension.url` é 1..1, e "uma extensão DEVE (SHALL) ter um valor (ou seja, um elemento value[x]) ou subextensões, mas não ambos". [extensibility](https://hl7.org/fhir/R4/extensibility.html#Extension)

**Q63 — C.** Para primitivos, o JSON usa "uma propriedade JSON com `_` prefixado ao nome do elemento", que contém o id e/ou as extensões. [json](https://hl7.org/fhir/R4/json.html#primitive)

**Q64 — A.** A URL canônica completa é obrigatória, e o nome da propriedade do valor carrega o tipo: `valueAddress`. [patient-birthPlace](https://hl7.org/fhir/R4/extension-patient-birthplace.html)

---

## Parte 2 — Solução de Problemas e Validação

### 2A. Erros de validação

**Q65 — B.** `Patient.name` é 0..*; em JSON "arrays são usados quando o item pode se repetir, mesmo que não se repita em uma instância específica". [json](https://hl7.org/fhir/R4/json.html)

**Q66 — C.** Um boolean FHIR é um boolean JSON; integer e decimal são números JSON. Somente os tipos do tipo string vão entre aspas. [json](https://hl7.org/fhir/R4/json.html#primitive)

**Q67 — A.** `date` é YYYY, YYYY-MM ou YYYY-MM-DD, sem hora e sem fuso horário. [datatypes](https://hl7.org/fhir/R4/datatypes.html#date)

**Q68 — D.** Binding required em um `code`: o valor deve ser um de `male | female | other | unknown`. Um implementador não pode mudar a força do binding do recurso base. [patient](https://hl7.org/fhir/R4/patient.html)

**Q69 — B.** `Observation.status` é 1..1, então a cardinalidade mínima foi violada; adicione um status válido. Um array vazio nunca é JSON válido em FHIR. [observation](https://hl7.org/fhir/R4/observation.html)

**Q70 — C.** Em XML, os "valores de tipos primitivos" ficam "em um atributo `value`", nunca como texto do elemento. [xml](https://hl7.org/fhir/R4/xml.html)

**Q71 — B.** `issue.expression` é uma expressão FHIRPath, e os índices em FHIRPath começam em 0, então `identifier[1]` é o segundo identifier. [operationoutcome](https://hl7.org/fhir/R4/operationoutcome.html), [fhirpath](https://hl7.org/fhir/R4/fhirpath.html)

**Q72 — D.** `issue.location` "está obsoleto (deprecated) porque é específico do XML. Foi substituído por issue.expression". [operationoutcome](https://hl7.org/fhir/R4/operationoutcome.html)

**Q73 — C.** dom-6 é "(apenas) uma diretriz de boa prática", e um warning "não é importante o suficiente para fazer a ação falhar". [domainresource](https://hl7.org/fhir/R4/domainresource.html#invs), [issue-severity](https://hl7.org/fhir/R4/valueset-issue-severity.html)

**Q74 — A.** fatal: "fez a ação falhar e nenhuma verificação adicional pôde ser feita"; error: "suficientemente importante para fazer a ação falhar". warning e information não causam falha. [issue-severity](https://hl7.org/fhir/R4/valueset-issue-severity.html)

**Q75 — B.** Com um binding extensible, a conformidade depende de existir um código no value set que se aplique ao conceito, o que exige revisão humana; por isso é um warning a ser revisado, e não algo a ignorar. [terminologies](https://hl7.org/fhir/R4/terminologies.html#extensible)

**Q76 — D.** `Extension.url` é 1..1 e "identifica o significado da extensão". [extensibility](https://hl7.org/fhir/R4/extensibility.html#Extension)

**Q77 — B.** "Objetos e arrays JSON nunca são vazios, e propriedades nunca têm valores null." `Patient.telecom` é opcional, então a propriedade é simplesmente omitida. [json](https://hl7.org/fhir/R4/json.html)

**Q78 — C.** O tipo de issue `invariant` significa que uma regra de validação de conteúdo (restrição) falhou; aqui, "dataAbsentReason SÓ DEVE estar presente se Observation.value[x] não estiver presente". Severidade `error` exige correção. [issue-type](https://hl7.org/fhir/R4/valueset-issue-type.html), [observation](https://hl7.org/fhir/R4/observation.html#invs)

**Q79 — D.** Um perfil pode aumentar a cardinalidade mínima (0..* para 1..*). A instância continua sendo FHIR base válido, mas não está em conformidade com o perfil até que um identifier seja adicionado. [profiling](https://hl7.org/fhir/R4/profiling.html#cardinality)

### 2B. Erros da API REST

**Q80 — A.** 400 Bad Request: "o recurso não pôde ser interpretado (parsed) ou falhou nas regras básicas de validação FHIR". [http](https://hl7.org/fhir/R4/http.html#create)

**Q81 — C.** 422 Unprocessable Entity: "o recurso proposto violou perfis FHIR aplicáveis ou regras de negócio do servidor". [http](https://hl7.org/fhir/R4/http.html#create)

**Q82 — B.** "Um GET para um recurso excluído retorna o código de status 410, enquanto um GET para um recurso desconhecido retorna 404." [http](https://hl7.org/fhir/R4/http.html#read)

**Q83 — D.** Update: "Se nenhum elemento id for fornecido, ou se o id divergir do id da URL, o servidor DEVE (SHALL) responder com um código de erro HTTP 400." [http](https://hl7.org/fhir/R4/http.html#update)

**Q84 — A.** Se a versão em If-Match não corresponder, "o servidor retorna um código de status 412 Precondition Failed em vez de atualizar o recurso". [http](https://hl7.org/fhir/R4/http.html#concurrency)

**Q85 — C.** Conditional create: nenhuma correspondência = cria; uma correspondência = o servidor ignora o POST e retorna 200 OK; várias correspondências = 412 Precondition Failed. [http](https://hl7.org/fhir/R4/http.html#ccreate)

**Q86 — B.** 403 Forbidden comunica "uma falha de autorização"; 401 Unauthorized significa que a autenticação foi tentada e falhou (ou é exigida). [security](https://hl7.org/fhir/R4/security.html)

**Q87 — D.** Uma busca bem-sucedida retorna 200 OK e um Bundle searchset com "zero ou mais recursos". Um 4xx/5xx significa que a busca não pôde ser executada, "e não que não há correspondências". [http](https://hl7.org/fhir/R4/http.html#search)

**Q88 — B.** Por padrão, os servidores DEVERIAM (SHOULD) ignorar parâmetros desconhecidos ou não suportados; "o cliente pode determinar quais parâmetros o servidor usou examinando o link self". `Prefer: handling=strict` pede um erro em vez disso. [search#errors](https://hl7.org/fhir/R4/search.html#errors)

**Q89 — C.** "Se o servidor se recusa a excluir recursos daquele tipo como política geral, então ele deveria retornar o código de status 405 Method not allowed." As interações suportadas estão em `CapabilityStatement.rest.resource.interaction.code`. [http](https://hl7.org/fhir/R4/http.html#delete), [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q90 — D.** "Se o servidor se recusa a excluir um recurso por motivos específicos daquele recurso, como integridade referencial, ele deveria retornar o código de status 409 Conflict." [http](https://hl7.org/fhir/R4/http.html#delete)

**Q91 — A.** A interação capabilities é `GET [base]/metadata`. [http](https://hl7.org/fhir/R4/http.html#capabilities)

**Q92 — C.** "No caso de uma transaction, todas as interações ou operações têm sucesso ou falham juntas." [http](https://hl7.org/fhir/R4/http.html#transaction)

**Q93 — B.** Em um batch, "cada entrada é tratada como se fosse uma interação individual", e o Bundle batch-response tem `entry.response.status` para cada entrada (começa com o código HTTP de 3 dígitos). [bundle](https://hl7.org/fhir/R4/bundle.html)

**Q94 — D.** 404 Not Found: "tipo de recurso não suportado, ou não é um endpoint FHIR". Nomes de tipos de recurso diferenciam maiúsculas/minúsculas e são no singular: `Patient`. [http](https://hl7.org/fhir/R4/http.html#create)

**Q95 — B.** "415 Unsupported Media Type quando o cliente envia um formato que não é suportado"; 406 Not Acceptable é para um cabeçalho `Accept` que pede um formato não suportado. Os formatos suportados estão em `CapabilityStatement.format`. [http](https://hl7.org/fhir/R4/http.html#mime-type)

### 2C. Validação por perfil

**Q96 — C.** `POST [base]/[Resource]/$validate` verifica o conteúdo sem armazená-lo e retorna um OperationOutcome. [resource-operation-validate](https://hl7.org/fhir/R4/resource-operation-validate.html)

**Q97 — A.** O parâmetro `profile` de `$validate` recebe a URL canônica da StructureDefinition. `_profile` é um parâmetro de busca sobre `meta.profile`, não uma solicitação de validação. [resource-operation-validate](https://hl7.org/fhir/R4/resource-operation-validate.html)

**Q98 — D.** "Esta operação retorna 200 OK quer o recurso seja válido ou não. Um erro 4xx ou 5xx significa que a própria validação não pôde ser realizada". O resultado é lido nos issues do OperationOutcome. [resource-operation-validate](https://hl7.org/fhir/R4/resource-operation-validate.html)

**Q99 — B.** Schema/Schematron "é o menos capaz — principalmente porque não está conectado a um servidor de terminologia"; o Schematron gerado para um perfil consegue testar cardinalidade e invariantes, "mas não bindings, e slicing não é bem suportado". O FHIR Validator cobre estrutura, cardinalidade, valores, bindings, invariantes e perfis. Observe que os servidores geralmente só validam contra perfis que já estão registrados neles. [validation](https://hl7.org/fhir/R4/validation.html)

**Q100 — C.** `meta.profile` é "uma lista de perfis ... com os quais este recurso afirma estar em conformidade". É uma afirmação (claim), não uma prova, e não substitui as regras da base. [resource](https://hl7.org/fhir/R4/resource.html#Meta)

---

## Parte 3 — Prática extra

### 3A. Casos de uso

**Q101 — C.** Um documento FHIR é "um Bundle de recursos do tipo "document" que tem um recurso Composition como primeiro recurso"; é "um conjunto imutável de recursos com uma apresentação fixa", atestado, e pode ser assinado. [documents](https://hl7.org/fhir/R4/documents.html)

**Q102 — A.** Em messaging, "uma "mensagem de solicitação" é enviada de uma aplicação de origem para uma aplicação de destino quando um evento acontece"; o Bundle tem tipo `message` e um MessageHeader como primeiro recurso. [messaging](https://hl7.org/fhir/R4/messaging.html)

**Q103 — D.** Subscription define uma "assinatura baseada em push, de um servidor para outro sistema". Seus critérios são strings de busca, e o tipo de canal é `rest-hook | websocket | email | sms | message`. [subscription](https://hl7.org/fhir/R4/subscription.html)

**Q104 — B.** Extrações grandes usam `$export` com o padrão assíncrono (`Prefer: respond-async`, 202 Accepted, consulta periódica do status). [async](https://hl7.org/fhir/R4/async.html)

**Q105 — A.** A API RESTful oferece as interações simples de criar/ler/atualizar/excluir em recursos individuais. O módulo de troca (exchange) lista cinco métodos: API RESTful, Messaging, Documents, Services e Banco de Dados / Armazenamento Persistente. [exchange-module](https://hl7.org/fhir/R4/exchange-module.html)

**Q106 — D.** EpisodeOfCare é "uma associação entre um paciente e uma organização / prestador(es) de saúde durante a qual podem ocorrer encontros (encounters)"; ele "é o contêiner que pode ligar uma série de Encounters" relativos a uma condição ou problema. [episodeofcare](https://hl7.org/fhir/R4/episodeofcare.html)

**Q107 — B.** Questionnaire é o "conjunto estruturado de perguntas" (a definição do formulário); QuestionnaireResponse "fornece uma lista completa ou parcial de respostas a um conjunto de perguntas". [questionnaireresponse](https://hl7.org/fhir/R4/questionnaireresponse.html)

**Q108 — C.** Consent é "um registro das escolhas de um consumidor de serviços de saúde, que permite ou nega a destinatário(s) ou papel(éis) de destinatário identificados" realizar ações; isso inclui diretivas de consentimento de privacidade. [consent](https://hl7.org/fhir/R4/consent.html)

**Q109 — A.** Coverage é o "instrumento financeiro que pode ser usado para reembolsar ou pagar produtos e serviços de saúde"; inclui seguro/plano de saúde e pagamento próprio. Claim é a solicitação de pagamento. [coverage](https://hl7.org/fhir/R4/coverage.html)

**Q110 — D.** AdverseEvent é um "evento real ou potencial/evitado que causa lesão física não intencional, resultante de cuidados médicos ou para o qual eles contribuíram". AllergyIntolerance é uma propensão (um risco em exposição futura), não um evento. [adverseevent](https://hl7.org/fhir/R4/adverseevent.html)

**Q111 — B.** "Use o recurso Observation quando um sintoma se resolve sem gerenciamento ou acompanhamento de longo prazo"; "use Condition quando um sintoma exige gerenciamento ou acompanhamento de longo prazo, ou é usado como substituto de um diagnóstico ou problema ainda não determinado". [condition](https://hl7.org/fhir/R4/condition.html#bnr)

**Q112 — C.** "Appointment é usado para estabelecer uma data para o encontro, enquanto Encounter se aplica às informações sobre o encontro que de fato ocorreu." [encounter](https://hl7.org/fhir/R4/encounter.html#bnr)

**Q113 — B.** Em uma transaction "todas as interações ou operações têm sucesso ou falham juntas", e o servidor substitui as referências entre as entradas pelos ids que ele atribui ("Os servidores DEVEM substituir todos os links correspondentes no bundle"). Em um batch cada entrada é independente. [http#transaction](https://hl7.org/fhir/R4/http.html#transaction)

**Q114 — A.** Goal "descreve o(s) objetivo(s) pretendido(s) para o cuidado de um paciente, grupo ou organização". CarePlan descreve como os profissionais pretendem prestar o cuidado. [goal](https://hl7.org/fhir/R4/goal.html)

### 3B. Guias de implementação

**Q115 — A.** O Implementation Guide Registry em fhir.org lista "os guias de implementação definidos pela comunidade FHIR"; o registro completo de pacotes FHIR fica em registry.fhir.org. [IG registry](https://www.fhir.org/guides/registry/), [registry.fhir.org](https://registry.fhir.org/)

**Q116 — C.** O US Core "define as restrições mínimas sobre os recursos FHIR para criar os perfis US Core" e "documenta as interações RESTful FHIR mínimas ... para acessar dados de pacientes"; é a base para os guias do domínio (realm) dos EUA. [US Core](https://hl7.org/fhir/us/core/)

**Q117 — D.** O SMART App Launch "descreve um conjunto de padrões fundamentais baseados em OAuth 2.0 para que aplicações cliente obtenham autorização"; cobre o lançamento a partir do EHR (EHR launch) e o lançamento independente (standalone launch), e a descoberta em `.well-known/smart-configuration`. [SMART App Launch](https://hl7.org/fhir/smart-app-launch/)

**Q118 — B.** O perfil IHE MHD "define uma interface padronizada para o compartilhamento de documentos de saúde" e pode ser usado como API para uma rede de compartilhamento de documentos que usa XDS (transações como Find Document References e Retrieve Document). [IHE MHD](https://profiles.ihe.net/ITI/MHD/)

**Q119 — C.** O mCODE (minimal Common Oncology Data Elements) reúne "um conjunto central de elementos de dados estruturados para prontuários eletrônicos de oncologia"; é um guia do domínio (realm) dos EUA. [mCODE](https://hl7.org/fhir/us/mcode/)

**Q120 — A.** No US Core, o menu "FHIR Artifacts" contém Profiles and Extensions, Search Parameters and Operations, Terminology, Capability Statements e Examples. A maioria dos guias publicados segue o mesmo padrão (muitas vezes, uma única página "Artifacts"). [Perfis do US Core](https://hl7.org/fhir/us/core/profiles-and-extensions.html)

**Q121 — D.** As CapabilityStatements de um guia declaram as interações, parâmetros de busca, operações e perfis que os sistemas em conformidade devem suportar. [Capability statements do US Core](https://hl7.org/fhir/us/core/capability-statements.html)

**Q122 — B.** O perfil bp deriva de vitalsigns e fixa 85354-9 para o painel, 8480-6 para o componente sistólico e 8462-4 para o componente diastólico, com UCUM `mm[Hg]`. [bp](https://hl7.org/fhir/R4/bp.html)

**Q123 — C.** O perfil Vital Signs exige a categoria `vital-signs`, "um paciente em Observation.subject" (1..1) e "uma data e hora em effectiveDateTime ou effectivePeriod" (1..1). Um perfil pode tornar obrigatórios elementos que são opcionais. [vitalsigns](https://hl7.org/fhir/R4/vitalsigns.html), [observation-vitalsigns](https://hl7.org/fhir/R4/observation-vitalsigns.html)

**Q124 — B.** A redação do Study Guide: "Examine cada guia de implementação, leia o escopo, os casos de uso e as interações para determinar se é apropriado." [Study Guide](https://info.hl7.org/hubfs/Education/Brochures/HL7%20FHIR%20Foundational%20Implementer%20Exam%20Study%20Guide%20%281%29.pdf)

### 3C. Busca

**Q125 — D.** Busca por compartimento: `GET [base]/Patient/[id]/[tipo]?parâmetro(s)`. [search](https://hl7.org/fhir/R4/search.html#Introduction)

**Q126 — A.** Parâmetros compostos unem os valores dos componentes com `$`: `component-code-value-quantity=http://loinc.org|8480-6$lt60` é o exemplo da própria especificação. A opção B não amarra o código e o valor ao mesmo componente. [search#composite](https://hl7.org/fhir/R4/search.html#composite)

**Q127 — B.** Um intervalo são duas condições ligadas por E (AND) no mesmo parâmetro, com prefixos: `date=ge...&date=le...`. A vírgula significa OU (OR). [search#date](https://hl7.org/fhir/R4/search.html#date)

**Q128 — C.** Uma data só com o ano "equivale a um intervalo" que cobre o ano inteiro, então qualquer data de nascimento em 1990 corresponde. [search#date](https://hl7.org/fhir/R4/search.html#date)

**Q129 — D.** `:not` inverte a correspondência do código, e "isso inclui recursos que não têm valor para o parâmetro", ou seja, "pacientes que não têm gênero algum". [search#token](https://hl7.org/fhir/R4/search.html#token)

**Q130 — A.** `gender:missing=true` retorna "todos os recursos que não têm valor para o parâmetro gender". [search#modifiers](https://hl7.org/fhir/R4/search.html#modifiers)

**Q131 — B.** Em `_sort`, o prefixo `-` "indica ordem decrescente"; `_count` diz "quantos recursos devem ser retornados em uma única página". [search#sort](https://hl7.org/fhir/R4/search.html#sort), [search#count](https://hl7.org/fhir/R4/search.html#count)

**Q132 — C.** `_summary=count` retorna apenas o número de correspondências em `Bundle.total`, sem entradas (`_count=0` é tratado da mesma forma). [search#summary](https://hl7.org/fhir/R4/search.html#summary)

**Q133 — A.** `_elements` recebe uma lista, separada por vírgulas, de nomes de elementos base, como em `GET [base]/Patient?_elements=identifier,active,link`. [search#elements](https://hl7.org/fhir/R4/search.html#elements)

**Q134 — D.** `:exact` compara a string inteira, incluindo maiúsculas/minúsculas e acentos. Sem modificador, a comparação ignora maiúsculas/minúsculas e é do tipo "começa com". [search#string](https://hl7.org/fhir/R4/search.html#string)

**Q135 — B.** `GET [base]?_type=Observation,Condition&...`; quando `_type` é usado, "todos os outros parâmetros de busca DEVEM (SHALL) ser comuns a todos os tipos informados" (`_lastUpdated` é). [search#_type](https://hl7.org/fhir/R4/search.html#_type)

**Q136 — C.** A busca também pode ser `POST [base]/[tipo]/_search` com os parâmetros enviados "como uma submissão application/x-www-form-urlencoded". [search#Introduction](https://hl7.org/fhir/R4/search.html#Introduction)

**Q137 — A.** Parâmetros de referência aceitam `[id]`, `[tipo]/[id]` ou `[url]`; `subject=Patient/23` (ou `subject:Patient=23`) fixa o tipo. [search#reference](https://hl7.org/fhir/R4/search.html#reference)

### 3D. Respostas da API

**Q138 — B.** Create: "O servidor retorna um código de status HTTP 201 Created, e DEVE (SHALL) também retornar um cabeçalho Location", no formato `[base]/[tipo]/[id]/_history/[vid]` (sem a parte de histórico se o servidor não controla versões). [http#create](https://hl7.org/fhir/R4/http.html#create)

**Q139 — D.** `Prefer: return=minimal` pede nenhum corpo; `return=representation` pede o recurso completo; `return=OperationOutcome` pede um OperationOutcome com dicas e avisos. [http#ops](https://hl7.org/fhir/R4/http.html#ops)

**Q140 — A.** Os servidores retornam "um cabeçalho ETag com o versionId" (um ETag fraco, ex.: `W/"3141"`); o cliente o envia em `If-Match` para um update que leva a versão em conta. [http#versioning](https://hl7.org/fhir/R4/http.html#versioning), [http#concurrency](https://hl7.org/fhir/R4/http.html#concurrency)

**Q141 — C.** Conditional read: "Os servidores podem retornar 304 Not Modified quando o conteúdo não mudou". O suporte é opcional, e é por isso que o enunciado diz que o servidor o suporta; os clientes devem aceitar tanto o 304 quanto o conteúdo completo. [http#cread](https://hl7.org/fhir/R4/http.html#cread)

**Q142 — B.** O update retorna "200 OK ... se o recurso foi atualizado, ou um código de status 201 Created se o recurso foi criado". Se ids definidos pelo cliente não forem permitidos, a resposta seria 405. [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q143 — D.** Um delete bem-sucedido retorna "200 OK se a resposta contém um corpo (payload), ou 204 No Content sem corpo na resposta, ou 202 Accepted". [http#delete](https://hl7.org/fhir/R4/http.html#delete)

**Q144 — A.** `Bundle.entry.search.mode` é `match | include | outcome`, "por que isto está no conjunto de resultados". [bundle](https://hl7.org/fhir/R4/bundle.html)

**Q145 — C.** `Bundle.total` é "o número total de entradas do tipo 'match' em todas as páginas da busca"; recursos incluídos não são contados. [bundle](https://hl7.org/fhir/R4/bundle.html)

**Q146 — B.** "Os links são opacos para o cliente, não têm estrutura definida", e "o cliente deve usar os links fornecidos pelo servidor para percorrer as páginas". [http#paging](https://hl7.org/fhir/R4/http.html#paging)

**Q147 — D.** O servidor pode adicionar um OperationOutcome a um searchset; ele "NÃO DEVE (SHALL NOT) incluir issues com severidade fatal ou error" e é "marcado com Bundle.entry.search.mode igual a outcome". [http#search](https://hl7.org/fhir/R4/http.html#search)

**Q148 — A.** vread: `GET [base]/[tipo]/[id]/_history/[vid]`. As interações de histórico (`.../_history`) retornam um Bundle do tipo `history`. [http#vread](https://hl7.org/fhir/R4/http.html#vread)

**Q149 — C.** "401 Not Authorized — é necessária autorização para a interação que foi tentada". 403 significa que o cliente está autenticado, mas não tem permissão. [http#Status-Codes](https://hl7.org/fhir/R4/http.html#Status-Codes), [security](https://hl7.org/fhir/R4/security.html)

**Q150 — B.** Padrão assíncrono: o pedido inicial (kick-off) retorna "202 Accepted" e um "cabeçalho Content-Location com uma URL para as consultas de status seguintes"; a consulta de status retorna 202 enquanto está em andamento e 200 OK quando termina. [async](https://hl7.org/fhir/R4/async.html)
