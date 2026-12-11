# HL7 FHIR Foundational Implementer — Questões de Prática: Terminologia e Perfis (tradução PT-BR)

Original em inglês: [question_bank_terminology.md](question_bank_terminology.md).

> Nomes de recursos, elementos, códigos, URLs, trechos JSON e nomes de status HTTP foram mantidos em inglês, porque é assim que aparecem na prova e na especificação.

**Escopo:** sistemas de códigos, value sets, bindings, serviços de terminologia, StructureDefinition e perfis no FHIR R4. Continua o [question_bank_pt.md](question_bank_pt.md) (1–150) e o [question_bank_server_pt.md](question_bank_server_pt.md) (151–200).

| Bloco | Assunto | Questões |
|-------|---------|---------:|
| 5A | Sistemas de códigos e value sets | 201–212 |
| 5B | Bindings e tipos de dados codificados | 213–222 |
| 5C | Serviços de terminologia | 223–228 |
| 5D | StructureDefinition e fundamentos de perfis | 229–238 |
| 5E | Slicing, restrições e extensões em perfis | 239–250 |

**Formato:** igual ao da prova real: múltipla escolha, uma única melhor resposta, sem consulta, FHIR R4.

**Respostas:** em [question_bank_terminology_answers_pt.md](question_bank_terminology_answers_pt.md) (tradução) e [question_bank_terminology_answers.md](question_bank_terminology_answers.md) (original), com uma justificativa e a página da especificação R4 para cada uma.

---

# Parte 5 — Terminologia e Perfis

## 5A. Sistemas de códigos e value sets

**Q201.** Qual recurso declara a existência de um conjunto de códigos e define o seu significado?

- A. ValueSet
- B. CodeSystem
- C. ConceptMap
- D. NamingSystem

**Q202.** Um servidor tem um recurso CodeSystem do SNOMED CT que leva apenas os metadados (url, name, version) e nenhum dos conceitos. Qual valor de `CodeSystem.content` é adequado?

- A. complete
- B. example
- C. supplement
- D. not-present

**Q203.** Qual parte de um ValueSet guarda as regras (include e exclude) que definem quais códigos ele contém?

- A. `ValueSet.compose`
- B. `ValueSet.expansion`
- C. `ValueSet.expansion.contains`
- D. `ValueSet.concept`

**Q204.** Um value set deve conter o conceito SNOMED CT 73211009 (diabetes mellitus) e todos os seus descendentes. Qual é a melhor forma de defini-lo?

- A. `compose.include` com `system` SNOMED CT e uma lista `concept` que contém apenas 73211009
- B. `compose.exclude` com `system` SNOMED CT e o código 73211009
- C. `compose.include` com `system` SNOMED CT e um `filter` com `property` = `concept`, `op` = `is-a`, `value` = `73211009`
- D. `expansion.contains` com o código 73211009

**Q205.** Um código atende a uma regra `compose.include` e também a uma regra `compose.exclude` do mesmo value set. Qual é o resultado?

- A. O código está no value set, porque o include é processado por último
- B. O value set é inválido
- C. O código não está no value set; as exclusões prevalecem
- D. O código está no value set apenas se tiver um display

**Q206.** Um `compose.include` tem um `system`, mas nenhum `concept` e nenhum `filter`. O que o value set contém?

- A. Todos os códigos definidos por aquele sistema de códigos
- B. Nenhum código
- C. Apenas os códigos de nível mais alto do sistema de códigos
- D. Apenas os códigos usados em exemplos

**Q207.** Qual afirmação sobre `ValueSet.expansion` está correta?

- A. É a definição permanente do value set e nunca muda
- B. Deve sempre ser incluída quando um value set é publicado
- C. Guarda o mapeamento entre o value set e outros sistemas de códigos
- D. É a lista de códigos que o value set contém em um dado momento, calculada a partir do compose; pode mudar quando os sistemas de códigos mudam

**Q208.** Um remetente quer informar de qual edição e versão do SNOMED CT vem o seu código. Qual elemento leva essa informação?

- A. `Coding.system`
- B. `Coding.version`
- C. `Coding.display`
- D. `CodeableConcept.text`

**Q209.** O que `Coding.userSelected = true` indica?

- A. Esse coding foi escolhido diretamente pelo usuário, por exemplo em uma lista de opções
- B. O usuário digitou o código à mão, então ele pode ser inválido
- C. O coding foi adicionado por um serviço de tradução
- D. O coding é o único permitido no CodeableConcept

**Q210.** Uma Observation tem um Coding com `system` = `http://loinc.org`, `code` = `8867-4` (frequência cardíaca) e `display` = `"Body weight"` (peso corporal). Qual afirmação está correta?

- A. O display define o significado, então a Observation é um peso corporal
- B. O Coding é válido desde que o código exista
- C. Os receptores devem usar o que preferirem, entre code e display
- D. O significado vem de system + code; o display não corresponde ao sistema de códigos e deve ser corrigido (os validadores costumam apontar isso)

**Q211.** Uma organização quer adicionar nomes de exibição em português aos conceitos de um sistema de códigos que não é dela, sem mudar os códigos. O que é adequado?

- A. Um novo CodeSystem que copia todos os códigos com novos displays
- B. Um CodeSystem com `content` = `supplement` que complementa o sistema de códigos original
- C. Um ConceptMap do sistema de códigos para ele mesmo
- D. Mudar o display em todas as instâncias que usam os códigos

**Q212.** Uma organização quer publicar que um OID e uma URI identificam, ambos, o seu espaço de nomes de identificadores de pacientes. Qual recurso foi projetado para isso?

- A. CodeSystem
- B. ValueSet
- C. NamingSystem
- D. Identifier

## 5B. Bindings e tipos de dados codificados

**Q213.** O que significa um binding **preferred**?

- A. As instâncias são incentivadas a usar os códigos especificados, para interoperabilidade, mas não são obrigadas
- B. As instâncias devem usar um código do value set sempre que algum se aplicar
- C. Somente códigos do value set são permitidos
- D. O value set é apenas uma ilustração

**Q214.** Qual lista ordena as forças de binding da mais forte para a mais fraca?

- A. extensible, required, preferred, example
- B. example, preferred, extensible, required
- C. required, preferred, extensible, example
- D. required, extensible, preferred, example

**Q215.** Qual tipo de dado não pode ter um binding de terminologia?

- A. Coding
- B. boolean
- C. Quantity
- D. string

**Q216.** Um elemento base tem um binding **extensible**. Qual mudança um perfil pode fazer nesse binding?

- A. Torná-lo preferred
- B. Torná-lo example
- C. Torná-lo required, com um value set adequado ao elemento
- D. Remover o binding

**Q217.** Um elemento base tem um binding **required** para o value set VS1. Um perfil vincula o mesmo elemento ao value set VS2. Quando isso é válido?

- A. Quando VS2 contém apenas códigos que também estão em VS1 (um subconjunto)
- B. Sempre, porque um perfil pode substituir qualquer binding
- C. Quando VS2 adiciona códigos a VS1
- D. Apenas se a força do binding for mudada para extensible

**Q218.** Um elemento tem tipo de dado `Coding` (0..1). O remetente quer enviar um código SNOMED CT e um código local para o mesmo conceito. Qual afirmação está correta?

- A. Colocar os dois códigos em `Coding.code`, separados por vírgula
- B. Um Coding guarda apenas um código; levar vários códigos para o mesmo conceito exige um CodeableConcept
- C. Colocar o código local em `Coding.display`
- D. Repetir o elemento, porque um Coding pode se repetir

**Q219.** Uma Observation tem `"valueQuantity": { "value": 5, "unit": "milligram per deciliter", "system": "http://unitsofmeasure.org", "code": "mg/dL" }`. Quais partes tornam a unidade computável?

- A. Apenas `unit`
- B. `value` e `unit`
- C. `unit` e `code`
- D. `system` e `code`

**Q220.** O que `CodeableConcept.text` representa?

- A. O display do primeiro Coding
- B. Um comentário do clínico sobre a observação
- C. O conceito em linguagem humana, como foi visto, selecionado ou dito pelo usuário que registrou os dados
- D. Uma tradução do código para o idioma do receptor

**Q221.** Um CodeableConcept `Condition.code` tem dois codings: um código SNOMED CT para diabetes tipo 2 e um código local para hipertensão. O que está errado?

- A. Nada; um CodeableConcept pode guardar quaisquer códigos
- B. SNOMED CT não pode ser usado em Condition.code
- C. Um código local não pode ser combinado com SNOMED CT
- D. Todos os codings de um CodeableConcept devem representar o mesmo conceito; dois problemas diferentes exigem dois recursos Condition

**Q222.** Um CodeSystem tem `caseSensitive` = `true` e define o código `ABC`. Um remetente usa `abc`. Qual afirmação está correta?

- A. `abc` não é o mesmo código; maiúsculas e minúsculas devem coincidir exatamente
- B. `abc` é aceito, porque códigos são sempre comparados sem diferenciar maiúsculas
- C. `abc` só é válido em JSON
- D. `abc` é válido se o display for `ABC`

## 5C. Serviços de terminologia

**Q223.** Um formulário precisa de autocompletar: enquanto o usuário digita "diab", ele deve mostrar os códigos correspondentes de um value set. Qual requisição é adequada?

- A. `GET [base]/CodeSystem/$lookup?filter=diab`
- B. `GET [base]/ValueSet/$validate-code?url=[vs]&display=diab`
- C. `GET [base]/ValueSet/$expand?url=[vs]&filter=diab`
- D. `GET [base]/ValueSet?name=diab`

**Q224.** Uma aplicação precisa descobrir se um conceito SNOMED CT é descendente de outro (se é subsumido por ele). Qual operação é adequada?

- A. `ValueSet/$expand`
- B. `CodeSystem/$subsumes`
- C. `ConceptMap/$translate`
- D. `CodeSystem/$lookup`

**Q225.** Uma aplicação precisa converter um código local de laboratório no código LOINC correspondente, usando os mapeamentos que o laboratório publicou. Qual requisição é adequada?

- A. `GET [base]/ConceptMap/$translate?system=http://lab.example.org/codes&code=GLU&targetsystem=http://loinc.org`
- B. `GET [base]/CodeSystem/$lookup?system=http://lab.example.org/codes&code=GLU`
- C. `GET [base]/ValueSet/$expand?system=http://loinc.org&code=GLU`
- D. `GET [base]/CodeSystem/$subsumes?codeA=GLU&system=http://loinc.org`

**Q226.** Um cliente chama `ValueSet/$validate-code` para um código que não está no value set. O que o servidor retorna?

- A. 404 Not Found
- B. 422 Unprocessable Entity com um OperationOutcome
- C. 400 Bad Request
- D. 200 OK com um recurso Parameters cujo `result` é `false` (muitas vezes com uma `message`)

**Q227.** Onde um servidor de terminologia FHIR descreve quais sistemas de códigos e operações de terminologia ele suporta?

- A. Em um ValueSet chamado "capabilities"
- B. Na StructureDefinition de CodeSystem
- C. Em um recurso TerminologyCapabilities, retornado por `GET [base]/metadata?mode=terminology`
- D. Na `meta.tag` de cada CodeSystem

**Q228.** Um value set contém 100.000 códigos. Um cliente quer apenas os 20 primeiros da expansão. Qual requisição é adequada?

- A. `GET [base]/ValueSet/$expand?url=[vs]&_count=20&_sort=code`
- B. `GET [base]/ValueSet/$expand?url=[vs]&count=20` (e `offset` para os próximos)
- C. `GET [base]/ValueSet/$expand?url=[vs]&max=20`
- D. Não é possível; uma expansão é sempre retornada inteira

## 5D. StructureDefinition e fundamentos de perfis

**Q229.** Uma StructureDefinition é um perfil que restringe Observation. Qual valor de `StructureDefinition.derivation` ela tem?

- A. specialization
- B. constraint
- C. extension
- D. profile

**Q230.** Em um perfil, qual elemento informa a estrutura da qual o perfil deriva?

- A. `StructureDefinition.baseDefinition`
- B. `StructureDefinition.url`
- C. `StructureDefinition.context`
- D. `StructureDefinition.contextInvariant`

**Q231.** Qual afirmação sobre o differential e o snapshot de uma StructureDefinition está correta?

- A. O differential é a lista completa de elementos; o snapshot mostra só as mudanças
- B. Os dois sempre contêm os mesmos elementos
- C. O differential informa apenas o que o perfil muda em relação à sua base; o snapshot é o conjunto completo e calculado de elementos
- D. O snapshot é opcional e o differential é proibido em perfis

**Q232.** Qual das alternativas um perfil NÃO pode fazer?

- A. Tornar obrigatório um elemento opcional
- B. Restringir os tipos de um elemento a um subconjunto dos tipos da base
- C. Adicionar uma invariante
- D. Adicionar um novo elemento `Patient.favoriteColor` diretamente ao recurso

**Q233.** Um perfil restringe `Observation.value[x]` apenas ao tipo Quantity. Isso é permitido?

- A. Sim; um perfil pode restringir um elemento de escolha a um subconjunto dos seus tipos
- B. Não; elementos de escolha não podem ser alterados
- C. Apenas se o perfil também adicionar uma extensão
- D. Apenas para sinais vitais

**Q234.** No recurso base, `Observation.subject` é `Reference(Patient | Group | Device | Location)`. Qual mudança um perfil pode fazer?

- A. Adicionar Practitioner como alvo
- B. Restringi-lo a `Reference(Patient)`, opcionalmente a um perfil de Patient específico em `targetProfile`
- C. Mudá-lo de Reference para string
- D. Torná-lo um recurso contido

**Q235.** Um perfil exige que `Observation.category` contenha o coding `vital-signs`, mas ainda deve permitir outros codings e texto no mesmo CodeableConcept. O que ele deve usar?

- A. `fixedCodeableConcept`
- B. `defaultValueCodeableConcept`
- C. `maxValue`
- D. `patternCodeableConcept`

**Q236.** Um perfil define `Patient.name` com `min` = 1 e `mustSupport` = true. Um sistema remetente não tem o nome de um paciente e não envia `name`. Qual é o resultado?

- A. A instância está em conformidade, porque mustSupport significa que o elemento é opcional
- B. A instância está em conformidade, porque a cardinalidade base é 0..*
- C. A instância não está em conformidade, porque `min` = 1 torna o elemento obrigatório neste perfil
- D. A instância está em conformidade se a narrativa contiver um nome

**Q237.** Uma StructureDefinition define uma extensão. Qual conjunto de valores está correto?

- A. `kind` = `resource`, `type` = `Patient`, `derivation` = `specialization`
- B. `kind` = `complex-type`, `type` = `Extension`, `derivation` = `constraint`, `baseDefinition` = `http://hl7.org/fhir/StructureDefinition/Extension`
- C. `kind` = `logical`, `type` = `Extension`, sem baseDefinition
- D. `kind` = `primitive-type`, `type` = `string`, `derivation` = `constraint`

**Q238.** Um recurso deve declarar conformidade com a versão 1.2.0 do perfil `http://example.org/fhir/StructureDefinition/my-patient`. Como isso é escrito em `meta.profile`?

- A. `"http://example.org/fhir/StructureDefinition/my-patient|1.2.0"`
- B. `"http://example.org/fhir/StructureDefinition/my-patient/1.2.0"`
- C. `"http://example.org/fhir/StructureDefinition/my-patient?version=1.2.0"`
- D. `"my-patient#1.2.0"`

## 5E. Slicing, restrições e extensões em perfis

**Q239.** Um perfil exige que `Patient.identifier` contenha exatamente um MRN (system `http://hospital.example.org/mrn`) e possa conter um documento nacional, cada um com suas próprias regras. Qual técnica é usada?

- A. Dois elementos novos, `Patient.mrn` e `Patient.nationalId`
- B. Duas extensões em Patient
- C. Slicing de `Patient.identifier`, com uma fatia (slice) para cada tipo de identificador
- D. Um ConceptMap entre os sistemas de identificadores

**Q240.** No slicing da Q239, as fatias são diferenciadas por `Identifier.system`. Como o discriminador é definido?

- A. `type` = `type`, `path` = `system`
- B. `type` = `profile`, `path` = `$this`
- C. `type` = `exists`, `path` = `value`
- D. `type` = `value`, `path` = `system`

**Q241.** Um slicing tem `rules` = `closed`. O que isso significa?

- A. Não são permitidas repetições além das que correspondem a uma das fatias definidas
- B. As fatias devem aparecer em uma ordem fixa
- C. Outras repetições são permitidas em qualquer posição
- D. Outras repetições são permitidas apenas no final

**Q242.** Como as extensões costumam ser fatiadas em um perfil (por exemplo, `Patient.extension`)?

- A. Por `Extension.id`, com discriminador do tipo `exists`
- B. Pela posição no array
- C. Por `url`, com discriminador do tipo `value`
- D. Por `value[x]`, com discriminador do tipo `type`

**Q243.** Um perfil define uma fatia chamada `mrn` em `Patient.identifier`. Qual é o `ElementDefinition.id` dessa fatia?

- A. `Patient.identifier.mrn`
- B. `Patient.identifier:mrn`
- C. `Patient.mrn`
- D. `Patient.identifier[mrn]`

**Q244.** Um perfil precisa adicionar a regra "se `Observation.status` for final, um valor ou um dataAbsentReason deve estar presente". Como isso é expresso?

- A. Como texto livre em `ElementDefinition.comment`
- B. Como um novo binding
- C. Como uma extensão em Observation
- D. Como um `ElementDefinition.constraint` com uma `key`, uma `severity`, uma descrição `human` e uma `expression` FHIRPath

**Q245.** Uma instância viola uma restrição de perfil cuja `severity` é `warning`. Qual é o resultado?

- A. A instância é rejeitada
- B. A restrição é ignorada pelos validadores
- C. A instância continua em conformidade; os validadores relatam o problema como aviso (warning)
- D. O perfil passa a ser inválido

**Q246.** Em uma definição de extensão, o que `StructureDefinition.context` informa?

- A. Onde a extensão pode ser usada, por exemplo no recurso Patient ou em um elemento específico
- B. O tipo do valor da extensão
- C. O contexto clínico em que os dados foram coletados
- D. O guia de implementação dono da extensão

**Q247.** Qual afirmação sobre uma extensão complexa (formada por subextensões) está correta?

- A. A extensão externa tem um `value[x]` e as subextensões não têm url
- B. As subextensões devem usar URLs canônicas completas
- C. Extensões complexas não são permitidas no R4
- D. A extensão externa tem a url canônica completa e nenhum value[x]; cada subextensão tem sua própria url (muitas vezes relativa), como `"url": "city"`, e um valor

**Q248.** Um perfil precisa exigir que todo Patient tenha a extensão `patient-birthPlace`. Como isso é feito?

- A. Adicionando `birthPlace` como um novo elemento
- B. Fatiando `Patient.extension`, com uma fatia cujo `type.profile` é a URL canônica da extensão e cujo `min` é 1
- C. Definindo `mustSupport` = true em `Patient.address`
- D. Adicionando a extensão em `Patient.modifierExtension`

**Q249.** Qual recurso descreve um guia de implementação como um todo, incluindo os artefatos que ele define e os outros guias dos quais depende?

- A. ImplementationGuide
- B. CapabilityStatement
- C. StructureDefinition
- D. Bundle do tipo `collection`

**Q250.** Uma equipe valida instâncias contra um perfil do US Core com o FHIR Validator, e o validador informa que não encontra o perfil. Qual é a correção habitual?

- A. Remover `meta.profile` da instância
- B. Copiar os elementos do perfil para dentro da instância
- C. Carregar no validador o pacote do guia de implementação (por exemplo `hl7.fhir.us.core`) e suas dependências
- D. Mudar o `resourceType` da instância
