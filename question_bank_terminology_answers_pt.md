# Gabarito — Questões de Prática: Terminologia e Perfis (tradução PT-BR)

Questões: [question_bank_terminology_pt.md](question_bank_terminology_pt.md) (tradução) e [question_bank_terminology.md](question_bank_terminology.md) (original). Original em inglês: [question_bank_terminology_answers.md](question_bank_terminology_answers.md). Todas as referências são do FHIR R4 (`https://hl7.org/fhir/R4/`).

> Nomes de recursos, elementos, códigos e URLs foram mantidos em inglês. As citações da especificação foram traduzidas; SHALL aparece entre parênteses quando ajuda a reconhecer o termo na prova.

## Gabarito rápido

| Q | R | Q | R | Q | R | Q | R | Q | R |
|--:|:-:|--:|:-:|--:|:-:|--:|:-:|--:|:-:|
| 201 | B | 211 | B | 221 | D | 231 | C | 241 | A |
| 202 | D | 212 | C | 222 | A | 232 | D | 242 | C |
| 203 | A | 213 | A | 223 | C | 233 | A | 243 | B |
| 204 | C | 214 | D | 224 | B | 234 | B | 244 | D |
| 205 | C | 215 | B | 225 | A | 235 | D | 245 | C |
| 206 | A | 216 | C | 226 | D | 236 | C | 246 | A |
| 207 | D | 217 | A | 227 | C | 237 | B | 247 | D |
| 208 | B | 218 | B | 228 | B | 238 | A | 248 | B |
| 209 | A | 219 | D | 229 | B | 239 | C | 249 | A |
| 210 | D | 220 | C | 230 | A | 240 | D | 250 | C |

**Pontuação por assunto:**

| Bloco | Questões | Assunto |
|-------|----------|---------|
| 5A | 201–212 | Sistemas de códigos e value sets |
| 5B | 213–222 | Bindings e tipos de dados codificados |
| 5C | 223–228 | Serviços de terminologia |
| 5D | 229–238 | StructureDefinition e fundamentos de perfis |
| 5E | 239–250 | Slicing, restrições e extensões em perfis |

---

## 5A. Sistemas de códigos e value sets

**Q201 — B.** Um CodeSystem "declara a existência de um sistema de códigos, ou de um suplemento de sistema de códigos, e descreve suas propriedades principais". Um ValueSet seleciona códigos de sistemas de códigos para um uso; um ConceptMap faz o mapeamento entre eles. [codesystem](https://hl7.org/fhir/R4/codesystem.html)

**Q202 — D.** `CodeSystem.content` é `not-present | example | fragment | complete | supplement`. `not-present`: "Nenhum dos conceitos definidos pelo sistema de códigos está incluído no recurso CodeSystem" (comum para sistemas externos grandes, como o SNOMED CT). [codesystem](https://hl7.org/fhir/R4/codesystem.html), [codesystem-content-mode](https://hl7.org/fhir/R4/codesystem-content-mode.html)

**Q203 — A.** Um value set tem duas partes: o `compose` (a "definição lógica do conteúdo": regras de include e exclude) e a `expansion` (a lista de códigos que resulta dele). [valueset](https://hl7.org/fhir/R4/valueset.html)

**Q204 — C.** Um `filter` seleciona códigos por propriedade; `op` = `is-a` inclui o conceito e todos os seus descendentes. Uma lista `concept` incluiria só os códigos listados. [valueset](https://hl7.org/fhir/R4/valueset.html), [filter-operator](https://hl7.org/fhir/R4/valueset-filter-operator.html)

**Q205 — C.** `compose.exclude` remove códigos do conjunto definido pelos includes: "Excluir um ou mais códigos do value set". [valueset](https://hl7.org/fhir/R4/valueset.html)

**Q206 — A.** Um include que indica um system sem concepts nem filters inclui "todos os códigos" daquele sistema de códigos. [valueset](https://hl7.org/fhir/R4/valueset.html)

**Q207 — D.** A expansão é a lista de códigos em um determinado momento (`expansion.timestamp`), calculada a partir do compose; ela pode mudar quando os sistemas de códigos mudam, por isso costuma ser gerada sob demanda com `$expand`. [valueset](https://hl7.org/fhir/R4/valueset.html#expansion)

**Q208 — B.** `Coding.version` é "a versão do sistema de códigos que foi usada ao escolher este código". [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding)

**Q209 — A.** `Coding.userSelected`: "Indica que este coding foi escolhido diretamente por um usuário — por exemplo, em uma lista de itens disponíveis (códigos ou displays)". [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding)

**Q210 — D.** O significado de um Coding é dado por `system` + `code`. `display` é "uma representação do significado do código no sistema, seguindo as regras do sistema"; um display que não corresponde é um erro nos dados, e os validadores normalmente o apontam. [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding), [terminologies](https://hl7.org/fhir/R4/terminologies.html)

**Q211 — B.** Um suplemento de sistema de códigos (`content` = `supplement`, com `supplements` apontando para a base) adiciona designações e propriedades a um sistema de códigos existente "sem alterar o próprio sistema de códigos". [codesystem#supplements](https://hl7.org/fhir/R4/codesystem.html#supplements)

**Q212 — C.** NamingSystem é "um espaço de nomes curado que emite símbolos únicos dentro desse espaço para a identificação de conceitos, pessoas, dispositivos etc."; ele lista os ids únicos (OID, URI) que o identificam. [namingsystem](https://hl7.org/fhir/R4/namingsystem.html)

## 5B. Bindings e tipos de dados codificados

**Q213 — A.** Preferred: "As instâncias são incentivadas a usar os códigos especificados, para fins de interoperabilidade, mas não são obrigadas a fazê-lo para serem consideradas em conformidade." [terminologies#preferred](https://hl7.org/fhir/R4/terminologies.html#preferred)

**Q214 — D.** Da mais forte para a mais fraca: required, extensible, preferred, example. [terminologies#strength](https://hl7.org/fhir/R4/terminologies.html#strength)

**Q215 — B.** Os bindings se aplicam aos tipos codificados (`code`, `Coding`, `CodeableConcept`) e também a `Quantity` (para as unidades), `string` e `uri`. Um boolean não tem códigos a vincular. [terminologies#binding](https://hl7.org/fhir/R4/terminologies.html#binding)

**Q216 — C.** Perfis só podem tornar um binding mais forte. Um binding extensible pode virar required; um perfil não pode enfraquecê-lo nem removê-lo. [profiling#binding](https://hl7.org/fhir/R4/profiling.html#binding)

**Q217 — A.** Com um binding required na base, um perfil só pode vincular a um value set que contenha um subconjunto dos códigos do value set da base; adicionar códigos quebraria as regras da base. [profiling#binding](https://hl7.org/fhir/R4/profiling.html#binding)

**Q218 — B.** Um Coding é "uma referência a um código definido por um sistema de terminologia": um system, um code. Um CodeableConcept guarda vários Codings para o mesmo conceito. [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding), [datatypes#CodeableConcept](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q219 — D.** `Quantity.unit` é uma unidade legível por pessoas; `system` + `code` dão "uma forma processável por computador da unidade em algum sistema de representação de unidades" (UCUM). [datatypes#Quantity](https://hl7.org/fhir/R4/datatypes.html#Quantity)

**Q220 — C.** `CodeableConcept.text`: "Uma representação do conceito em linguagem humana, como foi visto/selecionado/dito pelo usuário que registrou os dados e/ou que representa o significado pretendido pelo usuário." [datatypes#CodeableConcept](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q221 — D.** Os codings de um CodeableConcept são representações alternativas de um mesmo conceito (por exemplo, o mesmo conceito em SNOMED CT e em um sistema local). Dois problemas diferentes são duas Conditions. [datatypes#CodeableConcept](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q222 — A.** `CodeSystem.caseSensitive`: "Se a comparação de códigos diferencia maiúsculas e minúsculas quando os códigos deste sistema são comparados entre si". Com `true`, `abc` e `ABC` são códigos diferentes. [codesystem](https://hl7.org/fhir/R4/codesystem.html)

## 5C. Serviços de terminologia

**Q223 — C.** `$expand` tem um parâmetro `filter`, "um filtro de texto aplicado para restringir os códigos retornados", pensado para autocompletar. `GET [base]/ValueSet?name=` busca recursos value set, não códigos. [valueset-operation-expand](https://hl7.org/fhir/R4/valueset-operation-expand.html)

**Q224 — B.** `CodeSystem/$subsumes` "testa a relação de subsunção entre o código/Coding A e o código/Coding B" e retorna equivalent, subsumes, subsumed-by ou not-subsumed. [codesystem-operation-subsumes](https://hl7.org/fhir/R4/codesystem-operation-subsumes.html)

**Q225 — A.** `ConceptMap/$translate` traduz um código de um value set ou sistema de códigos para outro usando concept maps; `targetsystem` indica o sistema de códigos de destino. [conceptmap-operation-translate](https://hl7.org/fhir/R4/conceptmap-operation-translate.html)

**Q226 — D.** `$validate-code` retorna um recurso Parameters com `result` (boolean) e, opcionalmente, `message` e `display`. Um código fora do value set é uma operação bem-sucedida com `result` = false. [valueset-operation-validate-code](https://hl7.org/fhir/R4/valueset-operation-validate-code.html)

**Q227 — C.** TerminologyCapabilities documenta "um conjunto de capacidades (comportamentos) de um servidor de terminologia FHIR"; o servidor o retorna em `GET [base]/metadata?mode=terminology`. [terminologycapabilities](https://hl7.org/fhir/R4/terminologycapabilities.html), [terminology-service](https://hl7.org/fhir/R4/terminology-service.html)

**Q228 — B.** `$expand` recebe `count` (quantos códigos retornar em uma página parcial) e `offset` (de onde começar, se um subconjunto for desejado) para paginar expansões grandes. `_count` é um parâmetro de busca. [valueset-operation-expand](https://hl7.org/fhir/R4/valueset-operation-expand.html)

## 5D. StructureDefinition e fundamentos de perfis

**Q229 — B.** `derivation` é `specialization | constraint`. Perfis são `constraint`; `specialization` é usado nos recursos e tipos de dados base. [structuredefinition](https://hl7.org/fhir/R4/structuredefinition.html)

**Q230 — A.** `baseDefinition` é a URL canônica da "definição que é a estrutura base para este tipo"; `type` indica o recurso ou tipo de dado restringido. [structuredefinition](https://hl7.org/fhir/R4/structuredefinition.html)

**Q231 — C.** O differential "descreve as diferenças em relação à definição base"; o snapshot é "um conjunto completo de elementos", com todas as regras herdadas aplicadas. [structuredefinition](https://hl7.org/fhir/R4/structuredefinition.html), [profiling](https://hl7.org/fhir/R4/profiling.html)

**Q232 — D.** Perfis restringem elementos existentes; não podem adicionar novos. Dados novos vão em extensões. [profiling](https://hl7.org/fhir/R4/profiling.html)

**Q233 — A.** "Restringir os tipos do elemento", por exemplo limitar value[x] a um único tipo, é uma das mudanças permitidas. [profiling](https://hl7.org/fhir/R4/profiling.html)

**Q234 — B.** Um perfil pode reduzir os tipos-alvo permitidos e apontar para perfis específicos com `targetProfile`; não pode adicionar alvos nem mudar o tipo de dado. [profiling](https://hl7.org/fhir/R4/profiling.html), [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q235 — D.** `pattern[x]`: a instância deve conter os valores do padrão e pode ter outros conteúdos. `fixed[x]`: o valor deve ser exatamente o valor fixo, sem nada a mais. [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q236 — C.** `min` = 1 torna o elemento obrigatório no perfil. `mustSupport`, sozinho, não faz isso; seu significado é definido pelo perfil ou pelo guia. [profiling#cardinality](https://hl7.org/fhir/R4/profiling.html#cardinality), [conformance-rules#mustSupport](https://hl7.org/fhir/R4/conformance-rules.html#mustSupport)

**Q237 — B.** Uma definição de extensão é uma StructureDefinition com `kind` = `complex-type`, `type` = `Extension`, `derivation` = `constraint` e a definição base de Extension; `context` informa onde ela pode ser usada. [defining-extensions](https://hl7.org/fhir/R4/defining-extensions.html)

**Q238 — A.** Uma referência canônica pode incluir uma versão depois de uma barra vertical: `[url]|[versão]`. [references#canonical](https://hl7.org/fhir/R4/references.html#canonical)

## 5E. Slicing, restrições e extensões em perfis

**Q239 — C.** O slicing divide um elemento que se repete em "um conjunto de subconjuntos" (fatias), cada um com suas próprias regras. [profiling#slicing](https://hl7.org/fhir/R4/profiling.html#slicing)

**Q240 — D.** Os tipos de discriminador são `value | exists | pattern | type | profile`. Fatias identificadas pelo valor de `Identifier.system` usam `type` = `value`, `path` = `system`. [profiling#discriminator](https://hl7.org/fhir/R4/profiling.html#discriminator)

**Q241 — A.** `rules` é `closed | open | openAtEnd`. `closed`: "Nenhum conteúdo adicional é permitido além do descrito pelas fatias deste perfil". `openAtEnd` é a opção D. [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q242 — C.** Extensões são fatiadas por `url`, com discriminador do tipo `value`; esse slicing já vem predefinido para `extension` e `modifierExtension`. [profiling#slicing](https://hl7.org/fhir/R4/profiling.html#slicing)

**Q243 — B.** Os ids de elemento indicam uma fatia com dois-pontos depois do caminho do elemento: `Patient.identifier:mrn`. [elementdefinition#id](https://hl7.org/fhir/R4/elementdefinition.html#id)

**Q244 — D.** `ElementDefinition.constraint` guarda invariantes: `key`, `severity` (error ou warning), `human` (a descrição) e `expression` (FHIRPath). [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html), [conformance-rules#constraints](https://hl7.org/fhir/R4/conformance-rules.html#constraints)

**Q245 — C.** A severidade de uma restrição é `error | warning`. Violar uma restrição de warning não tira a instância da conformidade; os validadores a relatam como aviso. [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q246 — A.** `StructureDefinition.context` "identifica os tipos de recurso ou elementos de tipo de dado aos quais a extensão pode ser aplicada" (tipo `element`, `extension` ou `fhirpath`, mais uma expressão). [defining-extensions#context](https://hl7.org/fhir/R4/defining-extensions.html#context)

**Q247 — D.** Uma extensão complexa tem subextensões em vez de um valor: "uma extensão DEVE (SHALL) ter um valor ... ou subextensões, mas não ambos". As subextensões costumam ter urls relativas. [extensibility](https://hl7.org/fhir/R4/extensibility.html#Extension), [defining-extensions](https://hl7.org/fhir/R4/defining-extensions.html)

**Q248 — B.** Um perfil adiciona uma extensão fatiando `extension` e restringindo uma fatia à definição da extensão (`type.profile` = sua URL canônica); `min` = 1 a torna obrigatória. [profiling#extensions](https://hl7.org/fhir/R4/profiling.html#extensions)

**Q249 — A.** ImplementationGuide é "um conjunto de regras sobre como o FHIR é usado para resolver um problema específico"; ele lista seus recursos (`definition.resource`) e dependências (`dependsOn`). [implementationguide](https://hl7.org/fhir/R4/implementationguide.html)

**Q250 — C.** Os validadores só conhecem os perfis carregados neles. Os perfis são distribuídos em pacotes (por exemplo, `hl7.fhir.us.core`), que precisam ser carregados junto com suas dependências. [validation](https://hl7.org/fhir/R4/validation.html), [pacotes](https://registry.fhir.org/)
