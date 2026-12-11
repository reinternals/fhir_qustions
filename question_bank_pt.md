# HL7 FHIR Foundational Implementer — Banco de Questões de Reforço (tradução PT-BR)

Original em inglês: [question_bank.md](question_bank.md).

> Nomes de recursos, elementos, códigos, URLs, trechos JSON/XML e nomes de status HTTP foram mantidos em inglês, porque é assim que aparecem na prova e na especificação.

**Escopo:** os dois domínios mais fracos da primeira tentativa.

| Parte | Domínio | Nota na primeira tentativa | Questões |
|-------|---------|---------------------------:|---------:|
| 1 | Modelo e Estrutura de Recursos | 35% | 1–64 |
| 2 | Solução de Problemas e Validação | 43% | 65–100 |
| 3 | Prática extra: casos de uso, guias de implementação, busca, respostas da API | variada | 101–150 |

**Formato:** igual ao da prova real — múltipla escolha, uma única melhor resposta, sem consulta, FHIR R4.
A prova real tem 100 questões em 3 horas (1,8 min por questão) e nota mínima de 60%.
Para simulá-la, faça as 100 questões de uma vez, com um cronômetro de 3 horas.

**Continuação:** as questões 151–200, sobre o servidor FHIR, estão em [question_bank_server_pt.md](question_bank_server_pt.md), e as 201–250, sobre terminologia e perfis, em [question_bank_terminology_pt.md](question_bank_terminology_pt.md).

**Respostas:** em [question_bank_answers_pt.md](question_bank_answers_pt.md) (tradução) e [question_bank_answers.md](question_bank_answers.md) (original), com uma justificativa e a página da especificação R4 para cada uma.

---

# Parte 1 — Modelo e Estrutura de Recursos

## 1A. Selecionar recursos com base em um caso de uso

**Q1.** Um médico pede um hemograma completo para um paciente. Qual recurso representa o próprio pedido?

- A. DiagnosticReport
- B. Observation
- C. ServiceRequest
- D. Task

**Q2.** Durante uma entrevista de conciliação medicamentosa, um paciente diz que toma ibuprofeno sem receita todos os dias. Não existe prescrição. Qual recurso registra melhor isso?

- A. MedicationRequest
- B. MedicationAdministration
- C. MedicationDispense
- D. MedicationStatement

**Q3.** Uma enfermeira registra que 500 mg de amoxicilina foram administrados a um paciente internado às 08:00. Qual recurso registra esse evento?

- A. MedicationAdministration
- B. MedicationStatement
- C. MedicationRequest
- D. Procedure

**Q4.** Um laboratório envia um painel de hematologia. A mensagem deve agrupar os resultados individuais, levar a conclusão geral do patologista e incluir o laudo formatado em PDF. Qual recurso faz isso?

- A. Composition
- B. DiagnosticReport
- C. DocumentReference
- D. Observation

**Q5.** Um sistema deve registrar que um recurso Patient foi criado a partir de uma integração HL7 v2 externa, qual motor de integração o transformou e quando, para que os consumidores possam avaliar a autenticidade e a confiabilidade do registro. Qual recurso se destina a isso?

- A. AuditEvent
- B. MessageHeader
- C. Task
- D. Provenance

**Q6.** Um responsável pela segurança precisa de uma entrada de log toda vez que um usuário visualiza o prontuário de um paciente. Qual recurso se destina a isso?

- A. AuditEvent
- B. Provenance
- C. Encounter
- D. Communication

**Q7.** Um laboratório precisa acompanhar o atendimento de um ServiceRequest: a quem o trabalho foi atribuído e se ele foi aceito, está em andamento ou foi concluído. Qual recurso deve usar?

- A. Um segundo ServiceRequest
- B. Procedure
- C. Task
- D. Appointment

**Q8.** A Dra. Silva atua como cardiologista no Hospital A e como clínica geral na Clínica B. Onde devem ser registrados a especialidade, a organização e o local de cada uma dessas atuações?

- A. Practitioner.qualification
- B. PractitionerRole
- C. Organization.contact
- D. CareTeam

**Q9.** Um clínico registra que o pai do paciente teve um infarto do miocárdio aos 52 anos. Qual recurso é o mais adequado?

- A. Condition, com o pai como subject
- B. RelatedPerson
- C. Observation
- D. FamilyMemberHistory

**Q10.** A mãe de um paciente pediátrico mede a temperatura da criança em casa. Ela não é paciente nem profissional de saúde, e deve ser referenciada como performer da Observation. Qual recurso a representa?

- A. Patient.contact
- B. Practitioner
- C. RelatedPerson
- D. Person

**Q11.** Uma aplicação de agendamento deve publicar os intervalos individuais de 30 minutos que podem ser marcados com um clínico. Qual recurso representa cada intervalo agendável?

- A. Slot
- B. Schedule
- C. Appointment
- D. Encounter

**Q12.** Um hospital armazena resumos de alta digitalizados como arquivos PDF. Ele precisa indexá-los com metadados (paciente, tipo, autor, data) para que outros sistemas possam encontrá-los e recuperá-los. Qual recurso deve ser usado?

- A. Binary
- B. Composition
- C. Media
- D. DocumentReference

**Q13.** Qual par associa corretamente um recurso de "solicitação" (request) a um recurso de "evento" (event) que registra o seu cumprimento (solicitação → evento)?

- A. DiagnosticReport → ServiceRequest
- B. MedicationRequest → MedicationDispense
- C. Appointment → Slot
- D. Observation → Task

## 1B. Elementos, cardinalidade e flags

**Q14.** A definição de um recurso mostra a linha `identifier  Σ  0..*  Identifier`. Qual afirmação está correta?

- A. O elemento é obrigatório e pode se repetir
- B. O elemento é opcional, pode se repetir e faz parte do conjunto de resumo (summary)
- C. O elemento é opcional, pode ocorrer no máximo uma vez e é um modificador
- D. O elemento deve ser suportado por todas as implementações

**Q15.** Em uma tabela de definição de recurso, o que significa a flag `?!` ao lado de um elemento?

- A. O elemento está obsoleto (deprecated)
- B. O elemento deve ser suportado (must support)
- C. O elemento é um elemento modificador: seu valor pode mudar o significado do recurso ou de outros elementos
- D. O elemento é afetado por uma invariante

**Q16.** Qual dos seguintes elementos de Patient é um elemento modificador?

- A. Patient.name
- B. Patient.birthDate
- C. Patient.gender
- D. Patient.active

**Q17.** Uma aplicação recebe um recurso que contém uma `modifierExtension` que ela não reconhece, em dados que ela processa. Qual comportamento é aceitável pela especificação?

- A. Ignorar a extensão modificadora silenciosamente e processar o resto dos dados normalmente
- B. Rejeitar a instância, ou de outra forma garantir que os dados não sejam usados sem que a extensão seja revisada ou sem que um aviso acompanhe os dados
- C. Mover o conteúdo para uma `extension` comum e armazenar o recurso
- D. Excluir a extensão modificadora e armazenar o resto do recurso

**Q18.** O que a especificação FHIR base diz sobre "must support" (`mustSupport`)?

- A. Elementos com cardinalidade 1..1 nos recursos base são marcados como mustSupport
- B. Significa que o elemento deve estar sempre presente em uma instância
- C. Nenhum elemento da especificação base é marcado como mustSupport; um perfil que define essa flag deve deixar claro que tipo de "suporte" é exigido
- D. Significa que os receptores devem rejeitar instâncias em que o elemento esteja ausente

**Q19.** Quais elementos devem estar presentes em toda instância válida de Observation, segundo o recurso base do R4?

- A. status e code
- B. status, code e subject
- C. code e value[x]
- D. status, code, subject e effective[x]

**Q20.** Uma instância de Observation contém tanto `valueQuantity` quanto `valueString`. Qual afirmação está correta?

- A. É válida; value[x] pode se repetir
- B. É válida somente se ambos levarem a mesma informação
- C. É inválida; valueString deve ser movido para Observation.note
- D. É inválida; um elemento de escolha (value[x]) só pode aparecer uma vez, com um único tipo de dado

**Q21.** Sabe-se que um paciente faleceu, mas a data do óbito é desconhecida. Qual fragmento JSON registra isso corretamente em um recurso Patient?

- A. `"deceased": true`
- B. `"deceasedBoolean": true`
- C. `"deceasedDateTime": "unknown"`
- D. `"active": false`

**Q22.** Um laboratório não conseguiu produzir um resultado porque a amostra era inadequada. Como a Observation deve ser preenchida?

- A. Omitir value[x] e preencher dataAbsentReason
- B. Preencher valueString com "N/A" e preencher dataAbsentReason
- C. Preencher valueQuantity com 0 e preencher dataAbsentReason
- D. Omitir Observation.code

**Q23.** Uma medição de pressão arterial tem um valor sistólico e um diastólico. Qual é a forma padrão de representar ambos em uma única Observation?

- A. Dois elementos value[x] na mesma Observation
- B. Dois elementos Observation.component, cada um com seu próprio code e value[x]
- C. Duas entradas em Observation.category
- D. Um valueString como "120/80"

**Q24.** Qual mudança NÃO é permitida quando um perfil restringe um recurso base?

- A. Patient.identifier de 0..* para 1..*
- B. Patient.name de 0..* para 1..1
- C. Observation.status de 1..1 para 0..1
- D. Patient.birthDate de 0..1 para 0..0

**Q25.** Qual dos seguintes é um valor válido para o elemento `id` de um recurso (tipo de dado `id`)?

- A. `patient_001`
- B. `MRN#12345`
- C. `a7b3.c-9`
- D. Uma string de 80 letras

**Q26.** Qual dos seguintes NÃO é um valor `dateTime` válido?

- A. `2026`
- B. `2026-11`
- C. `2026-11-12T17:31:31-07:00`
- D. `2026-11-12T17:31:31`

**Q27.** Um hospital deve armazenar o número de prontuário (MRN) que atribui a cada paciente. Onde ele deve ficar?

- A. Patient.id, porque identifica o paciente de forma única
- B. Patient.identifier, com um system que identifica o espaço de nomes de MRN do hospital e o MRN como value
- C. Patient.meta.tag
- D. Patient.text

**Q28.** Qual afirmação sobre `Observation.component` está correta?

- A. É um tipo de dado complexo reutilizável que pode ser usado em qualquer recurso
- B. É um recurso contido
- C. É uma Reference para outra Observation
- D. É um BackboneElement definido dentro do recurso Observation, e pode ter tanto `extension` quanto `modifierExtension`

**Q29.** Em um Quantity, qual elemento indica que o valor real é, por exemplo, menor que o valor informado?

- A. Quantity.code
- B. Quantity.comparator
- C. Quantity.unit
- D. Quantity.system

**Q30.** Qual afirmação sobre o id lógico de um recurso (`Resource.id`) e seus identificadores de negócio (`identifier`) está correta?

- A. O id lógico identifica o recurso em um determinado servidor e pode ser diferente quando o recurso é copiado para outro servidor; os identificadores de negócio permanecem com a entidade do mundo real
- B. Ambos são atribuídos pelo servidor e mudam a cada atualização
- C. O id lógico é um identificador de negócio atribuído pela organização, e identifier é atribuído pelo servidor
- D. Um recurso pode ter vários ids lógicos, mas apenas um identifier

## 1C. Terminologia de um elemento

**Q31.** `Patient.gender` tem tipo de dado `code` com binding required para AdministrativeGender. Qual fragmento JSON está correto?

- A. `"gender": "F"`
- B. `"gender": { "coding": [ { "code": "female" } ] }`
- C. `"gender": "female"`
- D. `"gender": { "system": "http://hl7.org/fhir/administrative-gender", "code": "female" }`

**Q32.** Um elemento deve ser capaz de levar um conceito expresso com vários códigos de diferentes sistemas de códigos (por exemplo SNOMED CT e um código local), mais o texto livre original. Qual tipo de dado foi projetado para isso?

- A. code
- B. Coding
- C. string
- D. CodeableConcept

**Q33.** Um elemento do tipo CodeableConcept tem um binding **required** para um value set. O remetente tem apenas texto livre para o conceito. Qual afirmação está correta?

- A. A instância está em conformidade se CodeableConcept.text estiver preenchido
- B. A instância não está em conformidade: pelo menos um Coding com um código do value set deve estar presente; o texto não é um substituto aceitável
- C. A instância está em conformidade se o texto coincidir com o display de um código do value set
- D. A instância está em conformidade se for adicionada uma extensão data-absent-reason

**Q34.** Um elemento tem um binding **extensible**. O value set contém um código que se aplica ao conceito que está sendo enviado, mas o remetente envia apenas o seu próprio código local. Qual afirmação está correta?

- A. Em conformidade, porque bindings extensible permitem qualquer código
- B. Em conformidade, desde que o sistema de códigos local seja identificado por uma URI
- C. Não está em conformidade: quando um código do value set se aplica, ele deve ser usado (outros codings podem ser adicionados junto com ele)
- D. Não está em conformidade, porque códigos locais nunca podem ser usados com um binding extensible

**Q35.** Um elemento tem um binding **extensible**. Após revisão, nenhum código do value set cobre o conceito que precisa ser comunicado. O que o remetente pode fazer?

- A. Usar um código alternativo de fora do value set, ou apenas texto se não houver nenhum código disponível
- B. Nada; o elemento deve ser omitido
- C. Usar o código mais próximo do value set, mesmo que ele não se aplique
- D. Adicionar o código ao value set e então enviá-lo

**Q36.** `Observation.code` tem um binding **example** para códigos LOINC. O que isso significa?

- A. Códigos LOINC devem ser usados sempre que algum se aplicar
- B. Códigos LOINC são recomendados, e outros códigos exigem uma justificativa documentada
- C. Somente os códigos LOINC listados são válidos
- D. O value set apenas ilustra o tipo de código pretendido; não se espera que as instâncias usem seus códigos

**Q37.** Qual é a URI de `system` correta para LOINC em um Coding?

- A. `http://loinc.org`
- B. `https://www.loinc.org/codes`
- C. `http://hl7.org/fhir/sid/loinc`
- D. `LOINC`

**Q38.** Um registro de cardiologia quer restringir `Condition.code` a uma lista de 40 códigos SNOMED CT. Qual recurso define essa lista de códigos selecionados?

- A. CodeSystem
- B. ValueSet
- C. ConceptMap
- D. NamingSystem

**Q39.** Um laboratório deve publicar como seus códigos locais de exames correspondem a códigos LOINC. Qual recurso foi projetado para isso?

- A. ValueSet
- B. CodeSystem
- C. ConceptMap
- D. StructureDefinition

**Q40.** Qual fragmento JSON representa melhor um peso corporal computável de 72,5 kg em uma Observation?

- A. `"valueQuantity": 72.5`
- B. `"valueString": "72.5 kg"`
- C. `"valueQuantity": { "value": "72.5", "unit": "kg" }`
- D. `"valueQuantity": { "value": 72.5, "unit": "kg", "system": "http://unitsofmeasure.org", "code": "kg" }`

## 1D. Mecanismos de referência

**Q41.** Um sistema receptor conhece apenas o identificador nacional do paciente. Ele não tem nenhuma URL na qual um recurso Patient possa ser resolvido. Como ele deve preencher `Observation.subject`?

- A. Deixar Observation.subject vazio
- B. Usar Reference.identifier (uma referência lógica) com o system e o value do identificador
- C. Colocar o valor do identificador em Reference.reference
- D. Colocar o identificador em Observation.identifier

**Q42.** Quando é apropriado usar um recurso contido (contained)?

- A. Sempre que o recurso referenciado for pequeno, para economizar uma ida ao servidor
- B. Quando o recurso-alvo está armazenado em outro servidor
- C. Quando o conteúdo referenciado não tem identidade independente e não pode ser identificado fora do recurso que o contém
- D. Sempre que o alvo da referência precisar ser versionado

**Q43.** Um MedicationRequest contém um recurso Medication com `"id": "med1"` no seu array `contained`. Como `medicationReference` aponta para ele?

- A. `"reference": "Medication/med1"`
- B. `"reference": "contained/med1"`
- C. `"reference": "urn:uuid:med1"`
- D. `"reference": "#med1"`

**Q44.** Qual afirmação sobre recursos contidos está correta?

- A. Um recurso contido pode, ele próprio, conter outros recursos
- B. Um recurso contido deve ter meta.lastUpdated
- C. Um recurso contido deve ser referenciado de outro ponto do recurso que o contém, ou deve referenciar o recurso que o contém
- D. Um recurso contido pode ser lido diretamente em [base]/[type]/[id]

**Q45.** Uma Observation tem `"subject": { "reference": "Practitioner/77" }`. Qual afirmação está correta para o Observation base do R4?

- A. Válido, porque uma Reference pode apontar para qualquer tipo de recurso
- B. Inválido, porque Observation.subject permite apenas Patient, Group, Device ou Location
- C. Válido, se Reference.type for definido como "Practitioner"
- D. Inválido, porque a referência deve ser uma URL absoluta

## 1E. Capacidade de busca

**Q46.** Qual requisição encontra o paciente com MRN 12345 emitido por um hospital específico?

- A. `GET [base]/Patient?_id=12345`
- B. `GET [base]/Patient/12345`
- C. `GET [base]/Patient?identifier=http://hospital.example.org/mrn|12345`
- D. `GET [base]/Patient?identifier=http://hospital.example.org/mrn&value=12345`

**Q47.** Qual destes parâmetros de busca é definido para todos os tipos de recurso?

- A. `_lastUpdated`
- B. `birthdate`
- C. `code`
- D. `patient`

**Q48.** Qual requisição retorna as observações de frequência cardíaca (LOINC 8867-4) do paciente 123?

- A. `GET [base]/Observation?patient=123,code=http://loinc.org|8867-4`
- B. `GET [base]/Observation?patient=123|8867-4`
- C. `GET [base]/Patient/123?code=http://loinc.org|8867-4`
- D. `GET [base]/Observation?patient=123&code=http://loinc.org|8867-4`

**Q49.** Qual requisição retorna os pacientes cujo sobrenome é Silva OU Souza?

- A. `GET [base]/Patient?family=Silva&family=Souza`
- B. `GET [base]/Patient?family=Silva,Souza`
- C. `GET [base]/Patient?family=Silva|Souza`
- D. `GET [base]/Patient?family=Silva+Souza`

**Q50.** Qual requisição retorna os pacientes que têm tanto "Ana" QUANTO "Maria" como prenomes?

- A. `GET [base]/Patient?given=Ana,Maria`
- B. `GET [base]/Patient?given=Ana|Maria`
- C. `GET [base]/Patient?given=Ana&given=Maria`
- D. `GET [base]/Patient?given:and=Ana,Maria`

**Q51.** Qual requisição retorna os pacientes nascidos em ou após 1º de janeiro de 2000?

- A. `GET [base]/Patient?birthdate=ge2000-01-01`
- B. `GET [base]/Patient?birthdate>=2000-01-01`
- C. `GET [base]/Patient?birthdate=2000-01-01:ge`
- D. `GET [base]/Patient?birthdate:after=2000-01-01`

**Q52.** Um cliente envia `GET [base]/Patient?family=son` sem modificador. Quais sobrenomes correspondem, pelo comportamento padrão de busca de string?

- A. Apenas "son", exatamente com essas letras minúsculas
- B. "Johnson" e "Son"
- C. "Johnson", "Son" e "Sonnenberg"
- D. "Son" e "Sonnenberg"

**Q53.** Qual requisição retorna as Observations cujo subject é um Patient chamado "peter"?

- A. `GET [base]/Observation?subject=peter`
- B. `GET [base]/Observation?subject:Patient.name=peter`
- C. `GET [base]/Observation?_has:Patient:name=peter`
- D. `GET [base]/Observation?patient-name=peter`

**Q54.** Qual requisição retorna os Patients que têm pelo menos uma Observation com código 1234-5?

- A. `GET [base]/Patient?Observation.code=1234-5`
- B. `GET [base]/Patient?_include=Observation:code:1234-5`
- C. `GET [base]/Patient?_has:Observation:patient:code=1234-5`
- D. `GET [base]/Patient?_revinclude=Observation:code=1234-5`

**Q55.** Um cliente quer uma única resposta contendo os MedicationRequests que buscou e também os recursos Patient que eles referenciam. Qual requisição faz isso?

- A. `GET [base]/MedicationRequest?_revinclude=Patient:medicationrequest`
- B. `GET [base]/MedicationRequest?_contained=Patient`
- C. `GET [base]/MedicationRequest?_elements=patient`
- D. `GET [base]/MedicationRequest?_include=MedicationRequest:patient`

**Q56.** Um cliente quer o paciente 123 junto com todos os recursos Provenance que apontam para esse paciente. Qual requisição faz isso?

- A. `GET [base]/Patient?_id=123&_revinclude=Provenance:target`
- B. `GET [base]/Patient?_id=123&_include=Provenance:target`
- C. `GET [base]/Patient?_id=123&_include=Patient:provenance`
- D. `GET [base]/Provenance?_revinclude=Patient:123`

**Q57.** Onde um cliente pode descobrir quais parâmetros de busca um servidor específico suporta para o recurso Observation?

- A. Na StructureDefinition de Observation do servidor
- B. Na CapabilityStatement do servidor, em rest.resource.searchParam
- C. No link `self` de qualquer Bundle
- D. Em Observation.meta de qualquer instância

**Q58.** Um cliente precisa de todas as informações relacionadas ao paciente 123 (o registro do paciente) em uma única chamada. Qual requisição é adequada?

- A. `GET [base]/Patient/123?_summary=false`
- B. `GET [base]/Patient/123/_history`
- C. `GET [base]/Patient/123/$everything`
- D. `GET [base]/Patient?_id=123&_include=*`

**Q59.** Um cliente precisa apenas do resultado laboratorial mais recente de cada código de exame do paciente 123. Qual requisição é adequada?

- A. `GET [base]/Observation?patient=123&category=laboratory&_count=1`
- B. `GET [base]/Observation/$lastn?patient=123&category=laboratory`
- C. `GET [base]/Observation?patient=123&_summary=count`
- D. `GET [base]/Observation/$everything?patient=123`

**Q60.** Qual requisição retorna as Observations de um código de glicose cujo valor é maior que 180 mg/dL?

- A. `GET [base]/Observation?code=http://loinc.org|2339-0&value-quantity=gt180|http://unitsofmeasure.org|mg/dL`
- B. `GET [base]/Observation?code=http://loinc.org|2339-0&value-quantity>180 mg/dL`
- C. `GET [base]/Observation?code=http://loinc.org|2339-0&value=180:gt`
- D. `GET [base]/Observation?code=http://loinc.org|2339-0&value-quantity=180|mg/dL|gt`

## 1F. Extensões

**Q61.** Um projeto deve registrar o local de nascimento de um paciente. O recurso Patient não tem um elemento para isso. O que o implementador deve fazer primeiro?

- A. Colocar o local de nascimento em Patient.address com use = "old"
- B. Definir imediatamente uma nova extensão local
- C. Colocar o local de nascimento apenas em Patient.text
- D. Procurar uma extensão existente nas extensões padrão do FHIR, nos guias de implementação relevantes e nos registros

**Q62.** Qual afirmação sobre a estrutura de uma Extension está correta?

- A. url é opcional quando a extensão é definida no mesmo guia de implementação
- B. Ela deve ter uma url, e ou um value[x] ou extensões aninhadas, mas não ambos
- C. Ela deve ter uma url, um value[x] e pelo menos uma extensão aninhada
- D. Ela pode ter vários elementos value[x] de tipos diferentes

**Q63.** Em JSON, como uma extensão é anexada ao elemento primitivo `birthDate`?

- A. `"birthDate": { "value": "1970-03-30", "extension": [ ... ] }`
- B. `"birthDate.extension": [ ... ]`
- C. `"_birthDate": { "extension": [ ... ] }` ao lado de `"birthDate": "1970-03-30"`
- D. Elementos primitivos não podem ter extensões

**Q64.** A extensão padrão `http://hl7.org/fhir/StructureDefinition/patient-birthPlace` tem um valor do tipo Address. Qual fragmento é uma instância correta dela?

- A. `{ "url": "http://hl7.org/fhir/StructureDefinition/patient-birthPlace", "valueAddress": { "city": "Recife", "country": "BR" } }`
- B. `{ "url": "http://hl7.org/fhir/StructureDefinition/patient-birthPlace", "value": { "city": "Recife", "country": "BR" } }`
- C. `{ "valueAddress": { "city": "Recife", "country": "BR" } }`
- D. `{ "url": "patient-birthPlace", "valueString": "Recife, BR" }`

---

# Parte 2 — Solução de Problemas e Validação

## 2A. Solucionar erros de validação

**Q65.** Um validador rejeita este Patient. Qual é a ação corretiva?

```json
{
  "resourceType": "Patient",
  "name": { "family": "Silva", "given": ["Ana"] }
}
```

- A. Renomear `name` para `names`
- B. Colocar o valor de `name` dentro de um array, porque o elemento pode se repetir
- C. Mudar `given` de array para string
- D. Adicionar `"use": "official"` ao nome

**Q66.** Um validador aponta um erro neste fragmento de um Patient: `"active": "true"`. O que está errado?

- A. `active` não é um elemento de Patient
- B. O valor deve ser `"yes"` ou `"no"`
- C. Um boolean deve ser um boolean JSON (`true`), não uma string entre aspas
- D. `active` deve ser um array

**Q67.** Um validador aponta um erro em `"birthDate": "12/11/1990"` para um paciente nascido em 12 de novembro de 1990. Qual é o valor correto?

- A. `"1990-11-12"`
- B. `"12-11-1990"`
- C. `"1990/11/12"`
- D. `"1990-11-12T00:00:00"`

**Q68.** Um validador informa que o valor "M" de `Patient.gender` não está no value set obrigatório (required). Qual é a ação corretiva?

- A. Adicionar uma extensão com o valor original e manter "M"
- B. Mudar a força do binding para extensible
- C. Colocar o valor dentro de um CodeableConcept
- D. Substituir o valor por `male`, um código do value set AdministrativeGender

**Q69.** Um validador informa: "Observation.status: minimum required = 1, but only found 0" (mínimo exigido = 1, mas foi encontrado 0). Qual é a ação corretiva?

- A. Remover Observation.code
- B. Adicionar um elemento `status` com um código válido, como `final`
- C. Adicionar `"status": []`
- D. Nenhuma ação; esta mensagem é um aviso (warning)

**Q70.** Um servidor rejeita este XML. O que está errado?

```xml
<Patient xmlns="http://hl7.org/fhir">
  <birthDate>1990-11-12</birthDate>
</Patient>
```

- A. O namespace está errado
- B. birthDate não é permitido sem name
- C. O valor de um primitivo deve estar no atributo `value`: `<birthDate value="1990-11-12"/>`
- D. A data deve incluir um fuso horário

**Q71.** Um issue de OperationOutcome contém `"expression": ["Patient.identifier[1].system"]`. Onde está o problema?

- A. No system do primeiro identifier
- B. No system do segundo identifier
- C. Em todo identifier que tem um system
- D. No identifier cujo value é "1"

**Q72.** Qual elemento de `OperationOutcome.issue` é a forma atual (não obsoleta) de indicar em que ponto do recurso o problema ocorreu, usando FHIRPath?

- A. issue.location
- B. issue.diagnostics
- C. issue.details
- D. issue.expression

**Q73.** Um resultado de validação contém um único issue. Ele traz a diretriz de boa prática "A resource should have narrative for robust management" (um recurso deveria ter narrativa para um gerenciamento robusto) (dom-6), relatada com severidade `warning`. O que isso significa?

- A. O recurso é inválido e deve ser corrigido antes de ser enviado
- B. A validação não pôde ser realizada
- C. O recurso é válido; adicionar narrativa é recomendado, mas não obrigatório
- D. O servidor vai excluir o recurso

**Q74.** Quais severidades de issue indicam que a ação (por exemplo, uma validação ou um create) falhou?

- A. fatal e error
- B. error e warning
- C. warning e information
- D. Apenas fatal

**Q75.** Um validador informa um **warning** de que um coding não está no value set de um elemento com binding **extensible**. Qual é a resposta apropriada?

- A. Ignorá-lo; bindings extensible não impõem nenhuma obrigação ao remetente
- B. Revisá-lo: se um código do value set se aplica ao conceito, ele deve ser usado; se nenhum se aplica, o código alternativo é aceitável
- C. Tratá-lo como fatal; o recurso nunca poderá ser aceito
- D. Remover o elemento

**Q76.** Um validador aponta um erro neste fragmento. Qual é a ação corretiva?

```json
"extension": [ { "valueString": "Recife" } ]
```

- A. Renomear valueString para value
- B. Mover a extensão para `modifierExtension`
- C. Substituir o array por um único objeto
- D. Adicionar a `url` que identifica a definição da extensão

**Q77.** Um validador aponta um erro em `"telecom": []` em um Patient. Por quê?

- A. telecom é obrigatório e deve ter pelo menos uma entrada
- B. Em FHIR JSON, arrays e objetos nunca são vazios; a propriedade deve ser omitida quando não há valor
- C. telecom deve ser um objeto, não um array
- D. O array deve conter `null`

**Q78.** Uma Observation tem `valueQuantity` e também `dataAbsentReason`. O OperationOutcome contém um issue com `"severity": "error"` e `"code": "invariant"`. O que aconteceu e o que deve ser feito?

- A. Um binding de terminologia falhou; mudar o código da unidade
- B. Uma regra de cardinalidade falhou; adicionar um segundo valor
- C. Uma restrição (invariante) do recurso foi violada; remover dataAbsentReason, ou remover o valor se ele realmente estiver ausente
- D. Nada; issues de invariante são apenas informativos

**Q79.** Uma instância de Patient é válida em relação ao recurso Patient base, mas a validação contra um perfil informa "Patient.identifier: minimum required = 1, but only found 0". O que isso significa?

- A. A especificação base exige um identifier
- B. O perfil está errado, porque um perfil não pode tornar obrigatório um elemento opcional
- C. O validador está mal configurado
- D. O perfil restringe identifier a no mínimo 1; adicione um identifier para ficar em conformidade com o perfil

## 2B. Solucionar erros de servidor da API REST

**Q80.** Um cliente envia `POST [base]/Patient` com um corpo que não é um JSON bem formado. Qual código de status ele deve esperar?

- A. 400 Bad Request
- B. 404 Not Found
- C. 409 Conflict
- D. 422 Unprocessable Entity

**Q81.** Um cliente envia um Patient bem formado e estruturalmente válido, mas o servidor o rejeita porque ele viola um perfil que o servidor exige. Qual código de status corresponde a essa situação?

- A. 400 Bad Request
- B. 412 Precondition Failed
- C. 422 Unprocessable Entity
- D. 415 Unsupported Media Type

**Q82.** `GET [base]/Patient/123` retorna 410 Gone. O que isso significa?

- A. O recurso nunca existiu
- B. O recurso foi excluído
- C. O cliente não está autorizado
- D. O servidor está temporariamente indisponível

**Q83.** Um cliente envia `PUT [base]/Patient/123` com um corpo contendo `"id": "456"`. O que ele deve esperar?

- A. 200 OK; o servidor usa o id da URL
- B. 201 Created; um novo recurso 456 é criado
- C. 409 Conflict
- D. 400 Bad Request

**Q84.** Um cliente envia `PUT [base]/Patient/123` com o cabeçalho `If-Match: W/"3"`. A versão atual no servidor é 4. O que o servidor retorna?

- A. 412 Precondition Failed
- B. 200 OK
- C. 404 Not Found
- D. 422 Unprocessable Entity

**Q85.** Um cliente envia um create condicional com `If-None-Exist: identifier=http://hospital.example.org/mrn|12345`. Dois pacientes existentes correspondem ao critério. O que o servidor retorna?

- A. 201 Created
- B. 200 OK, sem criar nada
- C. 412 Precondition Failed
- D. 404 Not Found

**Q86.** Um cliente que se autenticou com sucesso recebe 403 Forbidden ao tentar criar uma Observation. Qual é a causa mais provável?

- A. A Observation não está bem formada
- B. O cliente não está autorizado a realizar essa ação, por exemplo, falta-lhe a permissão ou o escopo necessário
- C. O servidor não suporta o tipo de recurso Observation
- D. A URL base está errada

**Q87.** `GET [base]/Patient?family=Zzyzx` retorna 200 OK com um Bundle do tipo `searchset` sem entradas. O que isso significa?

- A. O servidor não conseguiu executar a busca
- B. O parâmetro de busca não é suportado
- C. O cliente deve tentar novamente com POST
- D. A busca foi executada com sucesso e nenhum recurso correspondeu

**Q88.** Um cliente busca `GET [base]/Observation?patient=123&foo=bar` e recebe observações que parecem não ter sido filtradas por `foo`. Como ele pode confirmar quais parâmetros o servidor realmente usou, e como pode pedir um erro em vez disso?

- A. Verificar Bundle.total; reenviar com `_strict=true`
- B. Verificar o link `self` do Bundle; reenviar com o cabeçalho `Prefer: handling=strict`
- C. Verificar Bundle.meta.tag; reenviar com `If-Match: *`
- D. Verificar o link `next` do Bundle; reenviar com `Prefer: return=minimal`

**Q89.** Um cliente envia `DELETE [base]/Patient/123` e recebe 405 Method Not Allowed. O que ele deve verificar?

- A. Se o recurso já foi excluído
- B. Se o cabeçalho If-Match foi enviado
- C. Se a CapabilityStatement do servidor lista a interação `delete` para Patient; o servidor pode não permitir a exclusão desse tipo de recurso
- D. Se o Patient tem narrativa

**Q90.** Um servidor se recusa a excluir Patient/123 porque outros recursos ainda o referenciam (integridade referencial). Qual código de status o cliente deve esperar?

- A. 404 Not Found
- B. 410 Gone
- C. 422 Unprocessable Entity
- D. 409 Conflict

**Q91.** Como um cliente obtém a CapabilityStatement de um servidor?

- A. `GET [base]/metadata`
- B. `GET [base]/CapabilityStatement/$current`
- C. `GET [base]/$capabilities`
- D. `OPTIONS [base]/Patient`

**Q92.** Um cliente envia um Bundle do tipo `transaction` com cinco entradas. Uma entrada falha na validação. Qual é o resultado?

- A. Quatro entradas são gravadas e uma é relatada como falha
- B. As entradas são gravadas até a que falhou
- C. A transaction inteira falha e nada é gravado
- D. O servidor converte o Bundle em um batch

**Q93.** Um cliente envia um Bundle do tipo `batch` com cinco entradas. Uma entrada falha. Como o cliente descobre qual foi?

- A. O batch inteiro é rejeitado com um único 400
- B. Lendo entry.response.status (e o outcome, se houver) de cada entrada no Bundle batch-response
- C. Lendo Bundle.total
- D. Chamando `GET [base]/_history`

**Q94.** Um cliente envia `POST [base]/Patients` com um recurso Patient válido e recebe 404 Not Found. Qual é a causa mais provável?

- A. O paciente ainda não existe
- B. O cliente não está autenticado
- C. O recurso falhou na validação de perfil
- D. A URL está errada: o tipo de recurso no caminho deve ser `Patient`

**Q95.** Um servidor suporta apenas JSON. Um cliente envia um recurso com `Content-Type: application/fhir+xml`. Qual código de status é apropriado?

- A. 406 Not Acceptable
- B. 415 Unsupported Media Type
- C. 422 Unprocessable Entity
- D. 404 Not Found

## 2C. Aplicar regras de perfil para validar uma instância de recurso

**Q96.** Um cliente quer que um servidor verifique um recurso Patient sem armazená-lo. Qual requisição faz isso?

- A. `POST [base]/Patient?_validate=true`
- B. `PUT [base]/Patient/$check`
- C. `POST [base]/Patient/$validate`
- D. `GET [base]/Patient/$validate`

**Q97.** Um cliente quer que um servidor valide um Patient contra um perfil específico. Qual requisição faz isso?

- A. `POST [base]/Patient/$validate?profile=http://example.org/fhir/StructureDefinition/my-patient`
- B. `POST [base]/Patient/$validate?_profile=my-patient`
- C. `POST [base]/StructureDefinition/my-patient/$validate`
- D. `POST [base]/Patient?_profile=http://example.org/fhir/StructureDefinition/my-patient`

**Q98.** Uma chamada `$validate` retorna HTTP 200 OK com um OperationOutcome que contém dois issues com severidade `error`. Como isso deve ser interpretado?

- A. O recurso é válido, porque o status é 200
- B. A validação não pôde ser realizada
- C. O recurso foi armazenado, com avisos
- D. A validação foi realizada e o recurso não é válido; os erros devem ser corrigidos

**Q99.** Uma equipe precisa verificar instâncias contra um perfil que inclui bindings de terminologia e slicing. Qual método de validação é o mais capaz para isso?

- A. XML Schema
- B. O FHIR Validator (ou a operação $validate de um servidor com o perfil carregado)
- C. Uma verificação de JSON bem formado
- D. XML Schema mais Schematron

**Q100.** Um recurso lista a URL de um perfil em `meta.profile`. O que isso significa?

- A. O servidor já validou o recurso contra esse perfil
- B. O recurso está isento da validação base
- C. O recurso afirma estar em conformidade com esse perfil; a afirmação pode ser verificada validando-o contra o perfil
- D. O perfil substitui a definição do recurso base, então as regras da base deixam de valer

---

# Parte 3 — Prática extra: casos de uso, guias de implementação, busca, respostas da API

## 3A. Casos de uso

**Q101.** Um hospital deve enviar um resumo de alta como um pacote único, atestado pelo autor, que pode ser assinado, é imutável e tem apresentação fixa. Qual paradigma de troca é adequado?

- A. API RESTful
- B. Messaging
- C. Documents
- D. Subscription

**Q102.** Quando um paciente é internado, o sistema de internação deve enviar uma notificação de evento a uma aplicação de destino. O conteúdo leva um cabeçalho que identifica o evento, a origem e o destino, e uma resposta é esperada. Qual paradigma de troca é adequado?

- A. Messaging
- B. Documents
- C. Um Bundle do tipo `collection`
- D. Exportação em massa (bulk export)

**Q103.** Uma aplicação quer que o servidor lhe envie (push) uma notificação sempre que uma nova Observation que atenda a determinados critérios de busca for criada, para que ela não precise ficar consultando (polling). O que ela deve usar?

- A. Uma interação `history` repetida a cada minuto
- B. Um Bundle do tipo `batch`
- C. Uma leitura condicional (conditional read)
- D. Um recurso Subscription com os critérios e um canal como `rest-hook`

**Q104.** Uma plataforma de análise de dados precisa extrair os dados de todos os pacientes de uma grande população de um servidor FHIR. A requisição vai levar muito tempo para ser processada. Qual abordagem é adequada?

- A. Um `GET [base]/Patient/[id]/$everything` para cada paciente, em uma transaction
- B. Um `$export` em massa usando o padrão de requisição assíncrona
- C. Um Bundle document com uma Composition por paciente
- D. Uma busca com `_count=1000000`

**Q105.** Uma aplicação móvel precisa ler e atualizar recursos individuais sob demanda, um de cada vez, com interações simples de criar, ler, atualizar e excluir. Qual paradigma de troca é adequado?

- A. API RESTful
- B. Documents
- C. Messaging
- D. Banco de dados / armazenamento persistente

**Q106.** Uma clínica assumiu a responsabilidade pelo cuidado do diabetes de um paciente por dois anos, e muitas consultas ocorreram nesse período. Qual recurso agrupa essas consultas sob a responsabilidade contínua da clínica por esse problema?

- A. Encounter
- B. CarePlan
- C. Appointment
- D. EpisodeOfCare

**Q107.** Um paciente preenche um formulário de admissão em um tablet. Qual recurso armazena as respostas que o paciente deu?

- A. Questionnaire
- B. QuestionnaireResponse
- C. Observation
- D. DocumentReference

**Q108.** Um paciente declara que seus dados não devem ser divulgados a pesquisadores. Qual recurso registra essa escolha?

- A. Provenance
- B. AuditEvent
- C. Consent
- D. Flag

**Q109.** Um sistema de faturamento deve registrar o plano de saúde que pode pagar pelo cuidado de um paciente. Qual recurso o representa?

- A. Coverage
- B. Claim
- C. Account
- D. Organization

**Q110.** Durante uma internação, um paciente recebe uma dose errada de medicamento e sofre uma lesão. Qual recurso registra essa ocorrência?

- A. AllergyIntolerance
- B. Condition
- C. DetectedIssue
- D. AdverseEvent

**Q111.** Na triagem, um paciente relata dor de cabeça. Ela passa no mesmo dia e não exige gerenciamento nem acompanhamento de longo prazo. Segundo a orientação da especificação, qual recurso deve registrar esse sintoma?

- A. Condition
- B. Observation
- C. AdverseEvent
- D. Goal

**Q112.** Uma clínica marca uma consulta para a próxima semana, e a consulta depois acontece. Qual recurso guarda as informações sobre a consulta que de fato ocorreu?

- A. Appointment
- B. Slot
- C. Encounter
- D. Schedule

**Q113.** Uma única requisição deve criar um Patient e um Encounter que referencia esse Patient. Se qualquer um dos dois falhar, nenhum pode ser armazenado. O que o cliente deve enviar?

- A. Um Bundle do tipo `batch`
- B. Um Bundle do tipo `transaction`, com o Encounter referenciando o `fullUrl` da entrada do Patient
- C. Um Bundle do tipo `collection`
- D. Duas requisições POST com cabeçalhos `If-None-Exist`

**Q114.** Uma equipe de cuidado registra o objetivo "HbA1c abaixo de 7% em seis meses" para um paciente. Qual recurso representa esse objetivo pretendido?

- A. Goal
- B. CarePlan
- C. Observation
- D. ServiceRequest

## 3B. Guias de implementação

**Q115.** Um implementador quer descobrir quais guias de implementação publicados existem para um tema como "genômica". Onde ele deve procurar primeiro?

- A. No Implementation Guide Registry em fhir.org (e no registro de pacotes FHIR em registry.fhir.org)
- B. No endpoint `[base]/metadata` de um servidor público de testes
- C. Na página de tipos de dados da especificação R4
- D. Na operação `$expand` de um servidor de terminologia

**Q116.** Um desenvolvedor nos Estados Unidos está construindo uma API pela qual os dados dos pacientes são acessados. Ele precisa do guia que define as restrições mínimas sobre os recursos FHIR e as interações RESTful mínimas para acessar dados de pacientes no domínio (realm) dos EUA. Qual guia de implementação é esse?

- A. mCODE
- B. IHE MHD
- C. US Core
- D. SMART App Launch

**Q117.** Uma aplicação que é iniciada de dentro de um EHR (prontuário eletrônico) precisa obter autorização para acessar a API FHIR do EHR, usando padrões baseados em OAuth 2.0. Qual guia de implementação define isso?

- A. US Core
- B. IHE MHD
- C. mCODE
- D. SMART App Launch

**Q118.** Várias organizações compartilham documentos de saúde por meio de uma infraestrutura baseada em XDS. Elas querem uma interface FHIR padronizada para fornecer, encontrar e recuperar esses documentos. Qual guia de implementação trata disso?

- A. SMART App Launch
- B. IHE MHD (Mobile access to Health Documents)
- C. mCODE
- D. US Core

**Q119.** Um centro oncológico dos EUA quer um conjunto central de elementos de dados estruturados para registros de oncologia. Qual guia de implementação trata disso?

- A. IHE MHD
- B. SMART App Launch
- C. mCODE
- D. Os perfis Vital Signs do R4

**Q120.** Em um guia de implementação como o US Core, onde fica a lista dos perfis que o guia define?

- A. Em "FHIR Artifacts", na página "Profiles and Extensions"
- B. Apenas na página "Downloads"
- C. No "Version History" (histórico de versões)
- D. Na lista de recursos da especificação FHIR base

**Q121.** Um desenvolvedor precisa descobrir quais interações RESTful e parâmetros de busca um servidor tem que suportar para estar em conformidade com um guia de implementação. Onde isso é definido?

- A. Na página de Terminologia do guia
- B. Nos exemplos do guia
- C. No registro de mudanças (change log) do guia
- D. Nas Capability Statements do guia

**Q122.** Qual afirmação sobre o perfil Blood Pressure (pressão arterial) do FHIR R4 (`http://hl7.org/fhir/StructureDefinition/bp`) está correta?

- A. Os valores sistólico e diastólico são duas Observations separadas, sem código de painel
- B. Observation.code é LOINC 85354-9 (painel de pressão arterial), e sistólica (8480-6) e diastólica (8462-4) são components com unidade mm[Hg]
- C. O resultado é enviado como valueString, por exemplo "120/80 mmHg"
- D. Observation.code é LOINC 8867-4, com dois elementos valueQuantity

**Q123.** Uma Observation é válida em relação ao recurso base e declara conformidade com o perfil Vital Signs do R4 (`http://hl7.org/fhir/StructureDefinition/vitalsigns`). Ela não tem `subject` nem `effective[x]`. Qual é o resultado?

- A. Está em conformidade, porque ambos os elementos são opcionais no recurso base
- B. Está em conformidade, desde que a categoria seja `vital-signs`
- C. Não está em conformidade: o perfil exige um Patient em subject e um effectiveDateTime ou effectivePeriod
- D. Está em conformidade, porque um perfil não pode tornar obrigatório um elemento opcional

**Q124.** Três guias de implementação parecem adequados para um projeto de troca de resultados laboratoriais. Como o implementador deve escolher entre eles?

- A. Escolher o publicado mais recentemente
- B. Examinar cada guia e ler seu escopo, casos de uso e interações para determinar se ele é apropriado para o projeto
- C. Escolher o que tem mais perfis
- D. Escolher qualquer um deles, porque todos os guias de implementação R4 são intercambiáveis

## 3C. Busca

**Q125.** Qual requisição usa o compartimento de Patient para retornar as observações de frequência cardíaca do paciente 23?

- A. `GET [base]/Observation/Patient/23?code=http://loinc.org|8867-4`
- B. `GET [base]/Patient/23?_type=Observation&code=http://loinc.org|8867-4`
- C. `GET [base]/Patient/23/$Observation?code=http://loinc.org|8867-4`
- D. `GET [base]/Patient/23/Observation?code=http://loinc.org|8867-4`

**Q126.** Qual requisição retorna Observations de pressão arterial cujo componente diastólico (LOINC 8462-4) está abaixo de 60, garantindo que o código e o valor pertençam ao mesmo componente?

- A. `GET [base]/Observation?component-code-value-quantity=http://loinc.org|8462-4$lt60`
- B. `GET [base]/Observation?component-code=http://loinc.org|8462-4&value-quantity=lt60`
- C. `GET [base]/Observation?component-code-value-quantity=http://loinc.org|8462-4,lt60`
- D. `GET [base]/Observation?component-code-value-quantity=http://loinc.org|8462-4:lt60`

**Q127.** Qual requisição retorna os Encounters que ocorreram entre 1º de janeiro de 2026 e 31 de janeiro de 2026?

- A. `GET [base]/Encounter?date=2026-01-01,2026-01-31`
- B. `GET [base]/Encounter?date=ge2026-01-01&date=le2026-01-31`
- C. `GET [base]/Encounter?date=ge2026-01-01,le2026-01-31`
- D. `GET [base]/Encounter?date=2026-01-01-2026-01-31`

**Q128.** O que `GET [base]/Patient?birthdate=1990` retorna?

- A. Apenas os pacientes nascidos em 1º de janeiro de 1990
- B. Um erro, porque é exigida uma data completa
- C. Os pacientes nascidos em qualquer momento de 1990
- D. Os pacientes nascidos em 1990 ou depois

**Q129.** O que `GET [base]/Patient?gender:not=male` retorna?

- A. Apenas os pacientes cujo gênero é `female`
- B. Apenas os pacientes cujo gênero é `female`, `other` ou `unknown`
- C. Apenas os pacientes que não têm gênero registrado
- D. Os pacientes cujo gênero não é `male`, incluindo os pacientes que não têm gênero registrado

**Q130.** Qual requisição retorna os pacientes que não têm gênero registrado?

- A. `GET [base]/Patient?gender:missing=true`
- B. `GET [base]/Patient?gender=null`
- C. `GET [base]/Patient?gender:not=*`
- D. `GET [base]/Patient?gender=`

**Q131.** Qual requisição retorna as Observations do paciente 23, com as mais recentes primeiro, dez por página?

- A. `GET [base]/Observation?patient=23&_sort=date:desc&_count=10`
- B. `GET [base]/Observation?patient=23&_sort=-date&_count=10`
- C. `GET [base]/Observation?patient=23&_order=desc&_limit=10`
- D. `GET [base]/Observation?patient=23&_sort=date&_count=-10`

**Q132.** Um cliente só precisa saber quantas Observations o paciente 23 tem, sem receber os recursos. Qual requisição faz isso?

- A. `GET [base]/Observation?patient=23&_total=only`
- B. `GET [base]/Observation?patient=23&_elements=count`
- C. `GET [base]/Observation?patient=23&_summary=count`
- D. `GET [base]/Observation?patient=23&_count=total`

**Q133.** Um cliente quer apenas os elementos `identifier` e `name` dos recursos Patient que correspondem à busca. Qual requisição faz isso?

- A. `GET [base]/Patient?family=Silva&_elements=identifier,name`
- B. `GET [base]/Patient?family=Silva&_include=identifier,name`
- C. `GET [base]/Patient?family=Silva&_summary=identifier,name`
- D. `GET [base]/Patient?family=Silva&_fields=identifier,name`

**Q134.** Um cliente envia `GET [base]/Patient?family:exact=Son`. Quais sobrenomes correspondem?

- A. "Son", "son" e "Sonnenberg"
- B. "Son" e "son"
- C. "Son" e "Sonnenberg"
- D. Apenas "Son"

**Q135.** Qual requisição busca recursos Observation e Condition juntos, entre os atualizados após 1º de janeiro de 2026?

- A. `GET [base]/Observation,Condition?_lastUpdated=gt2026-01-01`
- B. `GET [base]?_type=Observation,Condition&_lastUpdated=gt2026-01-01`
- C. `GET [base]/Observation?_include=Condition&_lastUpdated=gt2026-01-01`
- D. `GET [base]/_search?resource=Observation,Condition&_lastUpdated=gt2026-01-01`

**Q136.** Um cliente não pode colocar os critérios de busca na URL porque eles contêm dados sensíveis. Qual requisição realiza a mesma busca de Patient?

- A. `PUT [base]/Patient/_search` com um corpo JSON
- B. `POST [base]/Patient` com um recurso Parameters
- C. `POST [base]/Patient/_search` com os parâmetros em um corpo `application/x-www-form-urlencoded`
- D. `GET [base]/Patient/$search` com os parâmetros em cabeçalhos

**Q137.** `Observation.subject` pode referenciar vários tipos de recurso. Qual requisição retorna apenas as Observations cujo subject é o Patient 23?

- A. `GET [base]/Observation?subject=Patient/23`
- B. `GET [base]/Observation?subject=23:Patient`
- C. `GET [base]/Observation?subject.Patient=23`
- D. `GET [base]/Observation?subject=Patient|23`

## 3D. Respostas da API

**Q138.** Um cliente envia `POST [base]/Patient` com um recurso válido para um servidor que suporta versionamento. O que contém uma resposta bem-sucedida?

- A. 200 OK e um cabeçalho `Content-Location`
- B. 201 Created e um cabeçalho `Location` como `[base]/Patient/123/_history/1`
- C. 202 Accepted e nenhum cabeçalho
- D. 204 No Content e apenas um cabeçalho `ETag`

**Q139.** Após um update, um cliente não quer que o servidor devolva o recurso no corpo da resposta. Qual cabeçalho ele deve enviar?

- A. `Prefer: return=representation`
- B. `Prefer: return=OperationOutcome`
- C. `Accept: none`
- D. `Prefer: return=minimal`

**Q140.** Uma resposta de leitura inclui o cabeçalho `ETag: W/"3"`. O que ele é e como é usado?

- A. Ele leva o id de versão do recurso; o cliente pode enviá-lo em `If-Match` para um update que leva a versão em conta
- B. É o id lógico do recurso; o cliente o envia na URL
- C. É o número de correspondências; o cliente o usa para paginação
- D. É um token de autorização; o cliente o envia em `Authorization`

**Q141.** Um cliente tem a versão 3 de Patient/123 e envia `GET [base]/Patient/123` com `If-None-Match: W/"3"`. O recurso não mudou, e o servidor suporta leitura condicional. O que o servidor retorna?

- A. 200 OK com o recurso completo
- B. 412 Precondition Failed
- C. 304 Not Modified
- D. 404 Not Found

**Q142.** Um cliente envia `PUT [base]/Patient/abc`. Não existe nenhum recurso com esse id, e o servidor permite ids definidos pelo cliente. O que o servidor retorna?

- A. 200 OK
- B. 201 Created
- C. 404 Not Found
- D. 405 Method Not Allowed

**Q143.** `DELETE [base]/Patient/123` retorna 204 No Content. O que isso significa?

- A. O recurso não existia
- B. A exclusão foi colocada na fila e pode não acontecer
- C. O servidor não suporta delete
- D. A exclusão foi bem-sucedida e a resposta não tem corpo

**Q144.** Em um Bundle searchset, uma entrada tem `"search": { "mode": "include" }`. O que isso significa?

- A. O recurso não é, ele próprio, uma correspondência; ele foi adicionado por causa de `_include` ou `_revinclude`
- B. O recurso correspondeu aos critérios de busca
- C. A entrada é um OperationOutcome sobre a busca
- D. O recurso está contido em outro recurso

**Q145.** Um Bundle searchset tem `"total": 250` e 20 entradas. O que `total` significa?

- A. O número de entradas nesta página
- B. O tamanho máximo de página do servidor
- C. O número total de recursos correspondentes em todas as páginas
- D. O número de recursos daquele tipo no servidor

**Q146.** Uma busca retorna a primeira página de resultados. Como o cliente deve obter a próxima página?

- A. Adicionar `_page=2` à URL original
- B. Seguir a URL dada no link do Bundle com relação `next`, exatamente como o servidor a forneceu
- C. Adicionar `_offset=20` ao link `self`
- D. Repetir a busca com um `_count` maior

**Q147.** Uma busca retorna 200 OK. Uma entrada do Bundle searchset é um OperationOutcome com `search.mode = outcome` e um issue de severidade `warning`. O que isso significa?

- A. A busca falhou
- B. O OperationOutcome é um dos recursos correspondentes
- C. O cliente deve excluir essa entrada no servidor
- D. A busca teve sucesso; a entrada traz informações ou avisos sobre como a busca foi processada

**Q148.** Qual requisição retorna a versão 2 de Patient/123?

- A. `GET [base]/Patient/123/_history/2`
- B. `GET [base]/Patient/123?_version=2`
- C. `GET [base]/Patient/123/2`
- D. `GET [base]/Patient/_history/123/2`

**Q149.** Um cliente envia uma requisição sem credenciais e recebe 401. O que isso significa e o que o cliente deve fazer?

- A. O recurso não existe; o cliente deve verificar o id
- B. O recurso é inválido; o cliente deve corrigir o conteúdo
- C. É necessária autorização para a interação; o cliente deve se autenticar (por exemplo, obter ou renovar um token) e tentar novamente
- D. O servidor está indisponível; o cliente deve tentar novamente mais tarde

**Q150.** Um cliente inicia uma exportação demorada com `Prefer: respond-async`. O servidor retorna 202 Accepted com um cabeçalho `Content-Location`. O que o cliente deve fazer?

- A. Tratar isso como uma falha e reenviar a requisição
- B. Consultar periodicamente a URL em `Content-Location`; ela retorna 202 enquanto o processamento continua e 200 OK quando o resultado está pronto
- C. Ler o resultado no corpo da resposta
- D. Esperar o servidor chamar o cliente de volta; nenhuma outra requisição é necessária
