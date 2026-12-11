# Recursos FHIR R4 — Scope and Usage (tradução PT-BR)

Tradução da seção **Scope and Usage** (escopo e uso) de cada recurso listado em [Resource Index do FHIR R4](https://hl7.org/fhir/R4/resourcelist.html) (versão 4.0.1). São 146 recursos, na mesma organização da página original: grupos (Foundation, Base, Clinical, Financial, Specialized) e categorias.

**Como ler este documento**

- A tradução é integral: nenhuma frase foi resumida ou omitida. Onde o original tem erro de digitação, frase truncada ou incompleta, há uma *nota da tradução*.
- Nomes de recursos, elementos, códigos, valores de status e operações ficam em inglês (por exemplo `Appointment.status="proposed"`, `$expand`), porque é assim que aparecem na especificação e na prova.
- Palavras normativas aparecem com o termo original entre parênteses: DEVE (SHALL), NÃO DEVE (SHALL NOT), DEVERIA (SHOULD), PODE (MAY).
- Os números de seção do original (por exemplo "8.1.1.1") foram retirados dos subtítulos. Remissões como "veja abaixo" se referem à página original do recurso, que fica no link **Página R4**.
- **Maturidade:** nível FMM (0 a 5) informado na lista de recursos; **N** = conteúdo normativo. Veja [Maturity Levels](https://hl7.org/fhir/R4/versions.html#maturity).
- Alguns recursos (ExampleScenario, EnrollmentRequest, ResearchDefinition, ResearchElementDefinition e recursos Substance*) não têm texto de escopo na R4, ou têm só "Todo"; isso está indicado em cada um.

## Índice

| Grupo | Categoria | Recursos |
|---|---|---|
| Foundation | Conformance | [CapabilityStatement](#capabilitystatement), [StructureDefinition](#structuredefinition), [ImplementationGuide](#implementationguide), [SearchParameter](#searchparameter), [MessageDefinition](#messagedefinition), [OperationDefinition](#operationdefinition), [CompartmentDefinition](#compartmentdefinition), [StructureMap](#structuremap), [GraphDefinition](#graphdefinition), [ExampleScenario](#examplescenario) |
| Foundation | Terminology | [CodeSystem](#codesystem), [ValueSet](#valueset), [ConceptMap](#conceptmap), [NamingSystem](#namingsystem), [TerminologyCapabilities](#terminologycapabilities) |
| Foundation | Security | [Provenance](#provenance), [AuditEvent](#auditevent), [Consent](#consent) |
| Foundation | Documents | [Composition](#composition), [DocumentManifest](#documentmanifest), [DocumentReference](#documentreference), [CatalogEntry](#catalogentry) |
| Foundation | Other | [Basic](#basic), [Binary](#binary), [Bundle](#bundle), [Linkage](#linkage), [MessageHeader](#messageheader), [OperationOutcome](#operationoutcome), [Parameters](#parameters), [Subscription](#subscription) |
| Base | Individuals | [Patient](#patient), [Practitioner](#practitioner), [PractitionerRole](#practitionerrole), [RelatedPerson](#relatedperson), [Person](#person), [Group](#group) |
| Base | Entities #1 | [Organization](#organization), [OrganizationAffiliation](#organizationaffiliation), [HealthcareService](#healthcareservice), [Endpoint](#endpoint), [Location](#location) |
| Base | Entities #2 | [Substance](#substance), [BiologicallyDerivedProduct](#biologicallyderivedproduct), [Device](#device), [DeviceMetric](#devicemetric) |
| Base | Workflow | [Task](#task), [Appointment](#appointment), [AppointmentResponse](#appointmentresponse), [Schedule](#schedule), [Slot](#slot), [VerificationResult](#verificationresult) |
| Base | Management | [Encounter](#encounter), [EpisodeOfCare](#episodeofcare), [Flag](#flag), [List](#list), [Library](#library) |
| Clinical | Summary | [AllergyIntolerance](#allergyintolerance), [AdverseEvent](#adverseevent), [Condition](#condition), [Procedure](#procedure), [FamilyMemberHistory](#familymemberhistory), [ClinicalImpression](#clinicalimpression), [DetectedIssue](#detectedissue) |
| Clinical | Diagnostics | [Observation](#observation), [Media](#media), [DiagnosticReport](#diagnosticreport), [Specimen](#specimen), [BodyStructure](#bodystructure), [ImagingStudy](#imagingstudy), [QuestionnaireResponse](#questionnaireresponse), [MolecularSequence](#molecularsequence) |
| Clinical | Medications | [MedicationRequest](#medicationrequest), [MedicationAdministration](#medicationadministration), [MedicationDispense](#medicationdispense), [MedicationStatement](#medicationstatement), [Medication](#medication), [MedicationKnowledge](#medicationknowledge), [Immunization](#immunization), [ImmunizationEvaluation](#immunizationevaluation), [ImmunizationRecommendation](#immunizationrecommendation) |
| Clinical | Care Provision | [CarePlan](#careplan), [CareTeam](#careteam), [Goal](#goal), [ServiceRequest](#servicerequest), [NutritionOrder](#nutritionorder), [VisionPrescription](#visionprescription), [RiskAssessment](#riskassessment), [RequestGroup](#requestgroup) |
| Clinical | Request & Response | [Communication](#communication), [CommunicationRequest](#communicationrequest), [DeviceRequest](#devicerequest), [DeviceUseStatement](#deviceusestatement), [GuidanceResponse](#guidanceresponse), [SupplyRequest](#supplyrequest), [SupplyDelivery](#supplydelivery) |
| Financial | Support | [Coverage](#coverage), [CoverageEligibilityRequest](#coverageeligibilityrequest), [CoverageEligibilityResponse](#coverageeligibilityresponse), [EnrollmentRequest](#enrollmentrequest), [EnrollmentResponse](#enrollmentresponse) |
| Financial | Billing | [Claim](#claim), [ClaimResponse](#claimresponse), [Invoice](#invoice) |
| Financial | Payment | [PaymentNotice](#paymentnotice), [PaymentReconciliation](#paymentreconciliation) |
| Financial | General | [Account](#account), [ChargeItem](#chargeitem), [ChargeItemDefinition](#chargeitemdefinition), [Contract](#contract), [ExplanationOfBenefit](#explanationofbenefit), [InsurancePlan](#insuranceplan) |
| Specialized | Public Health & Research | [ResearchStudy](#researchstudy), [ResearchSubject](#researchsubject) |
| Specialized | Definitional Artifacts | [ActivityDefinition](#activitydefinition), [DeviceDefinition](#devicedefinition), [EventDefinition](#eventdefinition), [ObservationDefinition](#observationdefinition), [PlanDefinition](#plandefinition), [Questionnaire](#questionnaire), [SpecimenDefinition](#specimendefinition) |
| Specialized | Evidence-Based Medicine | [ResearchDefinition](#researchdefinition), [ResearchElementDefinition](#researchelementdefinition), [Evidence](#evidence), [EvidenceVariable](#evidencevariable), [EffectEvidenceSynthesis](#effectevidencesynthesis), [RiskEvidenceSynthesis](#riskevidencesynthesis) |
| Specialized | Quality Reporting & Testing | [Measure](#measure), [MeasureReport](#measurereport), [TestScript](#testscript), [TestReport](#testreport) |
| Specialized | Medication Definition | [MedicinalProduct](#medicinalproduct), [MedicinalProductAuthorization](#medicinalproductauthorization), [MedicinalProductContraindication](#medicinalproductcontraindication), [MedicinalProductIndication](#medicinalproductindication), [MedicinalProductIngredient](#medicinalproductingredient), [MedicinalProductInteraction](#medicinalproductinteraction), [MedicinalProductManufactured](#medicinalproductmanufactured), [MedicinalProductPackaged](#medicinalproductpackaged), [MedicinalProductPharmaceutical](#medicinalproductpharmaceutical), [MedicinalProductUndesirableEffect](#medicinalproductundesirableeffect), [SubstanceNucleicAcid](#substancenucleicacid), [SubstancePolymer](#substancepolymer), [SubstanceProtein](#substanceprotein), [SubstanceReferenceInformation](#substancereferenceinformation), [SubstanceSpecification](#substancespecification), [SubstanceSourceMaterial](#substancesourcematerial) |

---

## Foundation (Fundação)

### Conformance (Conformidade)

#### CapabilityStatement

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/capabilitystatement.html)

A capability statement (declaração de capacidades) é uma parte essencial do arcabouço geral de conformidade do FHIR. Ela é usada como uma declaração das funcionalidades de um software real, ou de um conjunto de regras que uma aplicação deve oferecer. Essa declaração se conecta a todas as declarações detalhadas de funcionalidade, como [StructureDefinitions](https://hl7.org/fhir/R4/structuredefinition.html) e [ValueSets](https://hl7.org/fhir/R4/valueset.html). Essa declaração composta da capacidade de uma aplicação pode ser usada para testes de compatibilidade entre sistemas, para geração de código ou como base para uma avaliação de conformidade. Para mais informações sobre testes de conformidade, veja [Conformance Rules](https://hl7.org/fhir/R4/conformance-rules.html) e [Profiling FHIR](https://hl7.org/fhir/R4/profiling.html).

Especificamente, as capability statements são usadas de uma de três formas:

| Tipo | Regra |
|---|---|
| Instance (instância) | `implementation` deve estar presente e `software` pode estar presente |
| Capability (capacidade) | `implementation` deve estar ausente, `software` deve estar presente |
| Requirements (requisitos) | `implementation` e `software` devem estar ausentes |

**Instance: descrever uma implementação real**

Neste cenário, a capability statement descreve as capacidades de uma solução implantada e configurada, disponível em um determinado ponto de acesso ou conjunto de pontos de acesso. A declaração descreve exatamente como se comunicar com essa solução implantada e, assim, permite um certo grau de autoconfiguração das soluções de software.

Este é o tipo de declaração que se espera que as soluções FHIR RESTful disponibilizem quando a operação *capabilities* é chamada. É também o tipo de declaração que serve de base para o teste, a certificação ou o comissionamento de instalações específicas de software.

**Capability: descrever as capacidades de uma solução de software**

Neste cenário, a capability statement descreve as capacidades genéricas de uma aplicação de software ou de uma solução de componentes. A solução pode estar disponível para compra ou outra forma de aquisição e pode ser implantada e configurada em qualquer número de locais independentes. Como ela não depende de nenhuma implementação específica, o perfil não pode fornecer detalhes específicos, como endereços de endpoints. Ela também pode precisar documentar várias configurações em que a aplicação pode ser montada, ou descrever o grau de personalização associado à solução.

Este tipo de declaração pode ser usado como ferramenta de marketing por desenvolvedores de software e de sistemas para descrever formalmente suas capacidades. Também pode ser usado como base para testes de conformidade de soluções de software, independentemente de uma instalação específica.

**Requirements: descrever uma solução desejada**

Neste cenário, a capability statement descreve as capacidades de um sistema desejado. Ela pode ser usada como parte de um processo de desenho de arquitetura, para documentar as capacidades necessárias do sistema, ou como parte de um processo de RFP (solicitação de propostas), para documentar formalmente os requisitos de uma solução solicitada e os critérios pelos quais as propostas serão avaliadas.

Esses três tipos de perfis podem ser usados em conjunto. Uma declaração de requisitos pode ser comparada com as declarações de solução apresentadas pelos participantes de uma RFP. A declaração de solução de um pacote de software é o ponto de partida para a declaração de implementação associada a uma instalação específica desse pacote.

CapabilityStatements do tipo "requirement" descrevem quais capacidades são potencialmente relevantes; espera-se que documentação adicional ou extensões (veja [capabilitystatement-expectation](https://hl7.org/fhir/R4/extension-capabilitystatement-expectation.html)) dentro da CapabilityStatement façam declarações mais explícitas sobre o grau de expectativa associado a cada capacidade.

#### StructureDefinition

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/structuredefinition.html)

O recurso StructureDefinition descreve uma estrutura: um conjunto de definições de elementos de dados e suas regras de uso associadas. Essas definições de estrutura são usadas para descrever tanto o conteúdo definido na própria especificação FHIR (recursos, tipos de dados, os tipos de infraestrutura subjacentes) quanto a forma como essas estruturas são usadas nas implementações. Isso permite que as definições das estruturas sejam compartilhadas e publicadas por meio de repositórios de definições de estrutura, comparadas entre si e usadas como base para a geração de código, relatórios e interfaces de usuário.

Observe que, como parte da própria especificação, é publicado um [conjunto completo de definições de estrutura](https://hl7.org/fhir/R4/downloads.html#profiles) para todos os recursos e tipos de dados.

#### ImplementationGuide

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/implementationguide.html)

Um guia de implementação (IG) é um conjunto de regras sobre como os recursos FHIR são usados (ou devem ser usados) para resolver um problema específico, com documentação associada para apoiar e esclarecer o uso. Classicamente, os guias de implementação FHIR são publicados na web depois de gerados pelo [FHIR Implementation Guide Publisher](https://confluence.hl7.org/display/FHIR/IG+Publisher+Documentation).

O recurso `ImplementationGuide` é um único recurso que define o conteúdo lógico do IG, junto com as páginas de entrada importantes da publicação, de modo que o pacote lógico que o IG representa, de modo que o conteúdo seja computável.

Em particular, os validadores podem usar o recurso ImplementationGuide para validar conteúdo em relação ao guia de implementação como um todo. A expectativa de conformidade significativa introduzida pelo recurso ImplementationGuide é a ideia de Default Profiles (perfis padrão). Implementações podem estar em conformidade com vários guias de implementação ao mesmo tempo, mas isso exige que os guias sejam compatíveis (veja abaixo, na página original).

> Nota da tradução: a segunda frase do parágrafo acima está truncada no original em inglês ("so that the logical package that the IG represents, so that the contents are computable"); a tradução mantém a mesma construção.

#### SearchParameter

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/searchparameter.html)

Um recurso `SearchParameter` especifica um parâmetro de busca que pode ser usado na API RESTful para buscar ou filtrar um recurso. O recurso SearchParameter declara:

- como o cliente se refere ao parâmetro de busca
- como o servidor deve entender o parâmetro de busca
- em que ponto do recurso de origem o parâmetro faz a correspondência

#### MessageDefinition

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/messagedefinition.html)

Os implementadores devem estar familiarizados com os conceitos e descrições de mensageria encontrados em [Messaging using FHIR Resources](https://hl7.org/fhir/R4/messaging.html) antes de trabalhar com este recurso.

Este recurso é referenciado por [CapabilityStatement](https://hl7.org/fhir/R4/capabilitystatement.html#CapabilityStatement), por ele mesmo e por [MessageHeader](https://hl7.org/fhir/R4/messageheader.html#MessageHeader).

#### OperationDefinition

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/operationdefinition.html)

O recurso OperationDefinition fornece uma definição formal e computável de uma [operação](https://hl7.org/fhir/R4/operations.html) ou de [uma consulta nomeada (named query)](https://hl7.org/fhir/R4/search.html#advanced). O OperationDefinition tem dois propósitos principais:

- Permitir a determinação automática da compatibilidade entre sistemas
- Permitir a geração dinâmica de formulários para acionar as operações

Veja abaixo (na página original) mais informações sobre esses propósitos e sobre como as operações e as consultas nomeadas são executadas.

#### CompartmentDefinition

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/compartmentdefinition.html)

Cada recurso pode pertencer a um ou mais compartimentos lógicos. Um compartimento é um agrupamento lógico de recursos que compartilham uma propriedade em comum. Os compartimentos têm dois papéis principais:

- Funcionar como um mecanismo de acesso para encontrar rapidamente um conjunto de recursos relacionados
- Fornecer uma base de definição para aplicar rapidamente controle de acesso aos recursos

**Nota:**

No momento, definições de compartimento *só* podem ser definidas pela HL7 International. Isso porque a existência delas tem um impacto significativo no comportamento dos servidores.

#### StructureMap

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/structuremap.html)

O recurso *StructureMap* define um conjunto detalhado de regras que descrevem como uma [estrutura](https://hl7.org/fhir/R4/structuredefinition.html) se relaciona com outra, e fornece detalhes suficientes para permitir a conversão automatizada de instâncias.

A intenção do recurso structure map é permitir que um especialista em formatos e interoperabilidade especifique as relações completas entre duas estruturas (por exemplo, um documento CDA e um conjunto de recursos FHIR) e, então, muitos sistemas diferentes — tanto de teste quanto sistemas clínicos de produção — possam aproveitar isso para transformar automaticamente de um formato para o outro.

Os mapas são unidirecionais: eles mapeiam da estrutura de origem para a estrutura de destino, e nenhum mapa reverso está implícito. Mesmo que o mapeamento seja simples e sem perdas, não se pode presumir que não existam condições que possam se aplicar adicionalmente no sentido inverso.

A linguagem de mapeamento, junto com uma sintaxe concreta, é definida em detalhes em [the FHIR Mapping Language](https://hl7.org/fhir/R4/mapping-language.html). O recurso StructureMap representa a sintaxe abstrata, e a sintaxe concreta é a representação narrativa recomendada de um StructureMap. Veja também o [Tutorial](https://hl7.org/fhir/R4/mapping-tutorial.html).

#### GraphDefinition

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/graphdefinition.html)

O recurso GraphDefinition fornece uma definição formal e computável de um grafo de recursos — isto é, um conjunto coerente de recursos que formam um grafo ao seguir as referências. O recurso GraphDefinition define um conjunto e estabelece regras sobre ele. O recurso GraphDefinition pode ser usado para:

- Resumir um conjunto de perfis sobre recursos
- Definir um grafo de recursos a retornar em uma consulta
- Definir um grafo de recursos a incluir em um documento
- Documentar regras sobre a relação entre um conjunto de recursos, por exemplo: todos os recursos devem se referir ao mesmo paciente?

#### ExampleScenario

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/examplescenario.html)

"Todo" (a fazer). A especificação R4 não traz texto para esta seção.

### Terminology (Terminologia)

#### CodeSystem

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/codesystem.html)

A especificação de terminologia do FHIR se baseia em dois conceitos principais, definidos originalmente nos [HL7 v3 Core Principles](http://www.hl7.org/documentcenter/public/standards/V3/core_principles/infrastructure/coreprinciples/v3modelcoreprinciples.html):

- **code system** (sistema de códigos): declara a existência de um sistema de códigos, ou de um suplemento de sistema de códigos, e descreve suas propriedades principais; opcionalmente, define parte ou a totalidade do seu conteúdo. Também conhecido como ontologia, terminologia ou enumeração.
- **value set** (conjunto de valores): especifica um conjunto de códigos tirados de um ou mais sistemas de códigos, destinado ao uso em um contexto específico. Os value sets fazem a ligação entre as definições de `CodeSystem` e o seu uso em [elementos codificados](https://hl7.org/fhir/R4/terminologies.html).

Os sistemas de códigos definem quais códigos (símbolos e/ou expressões) existem e como eles são entendidos. Os value sets selecionam um conjunto de códigos de um ou mais sistemas de códigos para especificar quais códigos podem ser usados em um contexto específico.

O recurso CodeSystem é usado para declarar a existência de um sistema de códigos e suas propriedades principais:

- URL de identificação e versão
- Descrição, copyright, data de publicação e outros metadados
- Algumas propriedades principais do próprio sistema de códigos, por exemplo: se ele apresenta permanência de conceitos, se define uma gramática composicional e se os códigos que define diferenciam maiúsculas de minúsculas
- Quais filtros podem ser usados em value sets que usam o sistema de códigos em um elemento ValueSet.compose
- Quais propriedades de conceito são definidas pelo sistema de códigos

Além disso, o recurso CodeSystem pode listar alguns ou todos os conceitos do sistema de códigos, junto com suas propriedades básicas (code, display, definition), designações e propriedades adicionais. Recursos CodeSystem também podem ser usados para definir suplementos, que estendem um sistema de códigos existente com designações e propriedades adicionais.

O recurso CodeSystem não se destina a apoiar o processo de manutenção de sistemas de códigos. Em vez disso, o foco é publicar as propriedades e, opcionalmente, o conteúdo de um sistema de códigos para uso em todo o ecossistema FHIR, por exemplo para apoiar a expansão e a validação de value sets. Observe que os sistemas de códigos existentes importantes (e grandes) — SNOMED CT, LOINC, RxNorm, a família CID (ICD) etc. — têm seus próprios sistemas de manutenção e formatos de distribuição, e o CodeSystem em geral não é uma forma eficiente de distribuir o conteúdo deles, embora seja usado como uma forma de declarar os filtros e as propriedades associados a esses sistemas de códigos.

#### ValueSet

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/valueset.html)

A especificação de terminologia do FHIR se baseia em dois conceitos principais, definidos originalmente nos [HL7 v3 Core Principles](http://www.hl7.org/documentcenter/public/standards/V3/core_principles/infrastructure/coreprinciples/v3modelcoreprinciples.html):

- [`CodeSystem`](https://hl7.org/fhir/R4/codesystem.html): declara a existência de um sistema de códigos, ou de um suplemento de sistema de códigos, e descreve suas propriedades principais; opcionalmente, define parte ou a totalidade do seu conteúdo. Também conhecido como ontologia, terminologia ou enumeração.
- `ValueSet`: especifica um conjunto de códigos tirados de um ou mais sistemas de códigos, destinado ao uso em um contexto específico. Os value sets fazem a ligação entre as definições de [CodeSystem](https://hl7.org/fhir/R4/codesystem.html) e o seu uso em [elementos codificados](https://hl7.org/fhir/R4/terminologies.html).

Os value sets têm 2 aspectos:

- [`.compose`](https://hl7.org/fhir/R4/valueset-definitions.html#ValueSet.compose): uma definição de quais códigos se pretende que estejam no value set ("intensão")
- [`.expansion`](https://hl7.org/fhir/R4/valueset-definitions.html#ValueSet.expansion): a lista de códigos que de fato estão no value set sob um determinado conjunto de condições ("extensão") — veja [Value Set Expansion](https://hl7.org/fhir/R4/valueset.html#expansion)

O recurso `ValueSet` pode levar o `.compose` ou o `.expansion`, ambos, ou nenhum dos dois (se apenas os metadados estiverem sendo representados). Existe uma [operação "$expand"](https://hl7.org/fhir/R4/valueset-operation-expand.html), que pode ser usada para pedir a um servidor que gere uma expansão a partir das regras de composição, em um contexto específico, e uma [operação "$validate-code"](https://hl7.org/fhir/R4/valueset-operation-validate-code.html), que pode ser usada para pedir a um servidor que verifique se um determinado código ou conceito está no value set em um contexto específico.

#### ConceptMap

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/conceptmap.html)

Um concept map (mapa de conceitos) define um mapeamento de um conjunto de conceitos definidos em um sistema de códigos (comumente chamado de "system") para um ou mais conceitos definidos em outros sistemas de códigos. No contexto de mapeamento, um sistema pode ser um [sistema de códigos](https://hl7.org/fhir/R4/terminologies.html) típico, baseado em um padrão reconhecido ou em uma terminologia local (em qualquer uma de suas formas), ou, em alguns casos, pode ser um [sistema de códigos "implícito"](https://hl7.org/fhir/R4/conceptmap.html#implicit), que não se baseia em uma terminologia reconhecida, mas ainda assim representa um conjunto de "conceitos" que podem ser mapeados de forma útil. Os mapeamentos são unidirecionais — do sistema de origem para o sistema de destino. Em muitos casos, os mapeamentos reversos são válidos, mas não se pode presumir que seja assim.

Os mapeamentos entre conceitos de sistemas de códigos só devem ser definidos no contexto de um uso de negócio específico. O caso de uso de negócio normalmente é definido pela especificação dos value sets de origem e de destino. Os mapeamentos podem ser úteis em outros contextos, mas isso deve ser determinado com base no contexto de uso e no significado; não pode ser dado como certo automaticamente. Um exemplo em que o contexto de uso é importante para escolher o mapeamento correto é o mapeamento de uma terminologia clínica (por exemplo, SNOMED CT) para uma classificação (por exemplo, CID-10/ICD-10), seja para análise de dados, seja para faturamento. Os mapeamentos no contexto de análise de dados teriam como alvo uma classificação adequada (muitas vezes em um nível mais alto), enquanto no contexto de faturamento pode haver requisitos específicos a cumprir (por exemplo, apenas códigos de nível folha), o que pode resultar em vários mapeamentos para um único conceito de origem e, então, exigir informações adicionais além do próprio conceito de origem para selecionar o mapeamento final correto.

Observe que todos os sistemas de códigos (explícitos ou implícitos) representados no FHIR têm identificadores URI para value sets (também explícitos ou implícitos) que incluem o sistema de códigos inteiro, e esses [value sets "todos os códigos"](https://hl7.org/fhir/R4/terminology-service.html#4.6.5) podem ser usados para mapeamentos válidos em todos os contextos de uso apropriados para o sistema de códigos.

Cada mapeamento de um conceito do sistema de origem para o de destino inclui uma propriedade de [equivalência](https://hl7.org/fhir/R4/valueset-concept-map-equivalence.html), que especifica o quanto o mapeamento é semelhante (ou, em alguns casos, que não há mapeamento válido). Há um `element` para cada conceito ou campo do value set ou sistema de origem que precisa ser mapeado. Cada conceito de origem pode ter vários destinos:

- porque há vários mapeamentos possíveis (por exemplo, ambíguos)
- para especificar um mapa correto e indicar outros mapeamentos como inválidos
- quando há vários mapeamentos que dependem dos valores de outros elementos (dependsOn)

DEVERIA (SHOULD) haver pelo menos um destino para cada elemento, mas alguns concept maps incompletos podem não ter um destino para cada conceito.

Um conceito-chave para o recurso ConceptMap é a [operação $translate](https://hl7.org/fhir/R4/conceptmap-operation-translate.html). Essa operação é a definição formal de uma API pela qual um [servidor de terminologia](https://hl7.org/fhir/R4/terminology-service.html) pode permitir que clientes peçam que uma tradução seja feita com base no conteúdo do recurso ConceptMap. Como tal, ela também dá uma perspectiva útil sobre o uso operacional dos recursos ConceptMap em qualquer contexto.

#### NamingSystem

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/namingsystem.html)

Define um sistema de códigos ou um sistema de identificadores específico, para que ele possa ser registrado em um registro (registry), onde outros sistemas possam encontrar e entender um identificador.

#### TerminologyCapabilities

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/terminologycapabilities.html)

O recurso TerminologyCapabilities permite que um servidor de terminologia descreva como funciona o serviço de terminologia subjacente.

Um cliente pode obter a declaração TerminologyCapabilities de um [Terminology Service](https://hl7.org/fhir/R4/terminology-service.html) usando a [API capabilities](https://hl7.org/fhir/R4/http.html#capabilities):

```
GET [base]/metadata?mode=terminology
```

Isso retorna o recurso TerminologyCapabilities que se aplica ao próprio serviço.

### Security (Segurança)

#### Provenance

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/provenance.html)

O recurso Provenance (proveniência) rastreia informações sobre a atividade que criou, revisou, excluiu ou assinou uma versão de um recurso, descrevendo as entidades e os agentes envolvidos. Essas informações podem ser usadas para formar avaliações sobre a qualidade, a confiabilidade e a credibilidade do recurso, ou para indicar onde investigar mais a fundo as origens do recurso e das informações nele contidas.

[Recursos Provenance](https://hl7.org/fhir/R4/provenance.html) são uma asserção de registro que reúne informações sobre o contexto em que as informações de um recurso foram obtidas. Os recursos Provenance são preparados pela aplicação que inicia o create/update etc. do recurso. Um recurso [AuditEvent](https://hl7.org/fhir/R4/auditevent.html) contém informações que se sobrepõem, mas é criado à medida que os eventos ocorrem, para rastrear e auditar os eventos. Recursos AuditEvent costumam ser criados (embora não exclusivamente) pela aplicação que responde ao evento de read/query/create/update/etc.

#### AuditEvent

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/auditevent.html)

O audit event (evento de auditoria) se baseia nas definições de registro de auditoria do IHE-ATNA, originalmente da [RFC 3881](http://tools.ietf.org/html/rfc3881) e hoje mantidas pelo DICOM (veja [DICOM Part 15 Annex A5](http://medical.nema.org/medical/dicom/current/output/html/part15.html#sect_A.5)).

- ASTM E2147 – estabeleceu o conceito de logs de auditoria de segurança para a saúde, incluindo a contabilização das divulgações (accounting of disclosures)
- IETF RFC 3881 – definiu o modelo de informação (uma regra da IETF obrigou que ele fosse informativo)
- DICOM Audit Log Message – tornou o modelo de informação normativo e definiu o vocabulário, o binding de transporte e o schema
- IHE ATNA – define o agrupamento com transporte seguro e controles de acesso; e definiu registros de log de auditoria específicos para transações específicas do IHE
- NIST SP800-92 – mostra como fazer gestão e relatórios de logs de auditoria, de forma consistente com o nosso modelo
- HL7 PASS – definiu um Audit Service com responsabilidades e uma interface de consulta para uso em relatórios
- ISO 27789 – definiu o subconjunto de eventos de auditoria de que um EHR (prontuário eletrônico) precisaria
- ISO/HL7 10781 EHR System Functional Model Release 2
- ISO 21089 Trusted End-to-End Information Flows

Este recurso é mantido em colaboração entre HL7, DICOM e IHE.

O propósito principal deste recurso é a manutenção de informações de log de auditoria de segurança. No entanto, ele também pode ser usado para quaisquer necessidades de log de auditoria e para notificações simples baseadas em eventos.

#### Consent

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/consent.html)

O propósito deste recurso é ser usado para expressar um consentimento relativo à saúde. Há quatro usos previstos para o recurso Consent, todos eles acordos escritos ou verbais feitos por um consumidor de serviços de saúde [outorgante] ou por um representante pessoal a uma entidade autorizada [outorgado], relativos a ações autorizadas ou restritas, com quaisquer limitações de finalidade de uso e instruções de manuseio que a entidade autorizada deve cumprir:

- Privacy Consent Directive (diretiva de consentimento de privacidade): acordo para coletar, acessar, usar ou divulgar (compartilhar) informações.
- Medical Treatment Consent Directive (diretiva de consentimento de tratamento médico): consentimento para se submeter a um tratamento específico (ou registro da recusa em consentir).
- Research Consent Directive (diretiva de consentimento de pesquisa): consentimento para participar de um protocolo de pesquisa e para o compartilhamento de informações exigido.
- Advance Care Directives (diretivas antecipadas de vontade): consentimento a instruções para tratamentos médicos que possam vir a ser necessários (por exemplo, DNR — ordem de não reanimar).

Este recurso tem escopo para cobrir os quatro usos, mas, no momento, apenas o caso de uso de privacidade está modelado. O escopo do recurso pode mudar quando os outros escopos possíveis forem investigados, testados ou perfilados.

Uma instância FHIR de Consent Directive é considerada a Consent Directive codificada e juridicamente vinculante se atender aos requisitos de um domínio de política para um contrato exequível. Em alguns domínios, as assinaturas eletrônicas de uma ou de ambas as partes no conteúdo de uma representação codificada de um formulário de consentimento são consideradas suficientes para constituir uma Consent Directive juridicamente vinculante. Alguns domínios aceitam a assinatura eletrônica de um tabelião (notário) sobre a assinatura física ou eletrônica de uma das partes da Consent Directive como a comprovação adicional de identidade necessária para tornar juridicamente vinculante uma Consent Directive codificada. Outros domínios podem aceitar apenas uma assinatura física ou podem não exigir assinatura das partes.

Quaisquer que sejam os critérios para tornar juridicamente vinculante uma Consent Directive FHIR codificada, qualquer coisa que não seja uma representação juridicamente vinculante de uma Consent Directive deve ser identificada como tal, isto é, como um derivado da Consent Directive juridicamente vinculante, que tem um uso específico na gestão do fluxo de trabalho de Consent Directives.

**Definições:**

- **Consent (consentimento):** o registro das escolhas de política de um consumidor de serviços de saúde, que permite ou nega a destinatário(s) ou papel(éis) de destinatário identificados realizar uma ou mais ações dentro de um determinado contexto de política, para finalidades e períodos de tempo específicos.
- **Consent Directive (diretiva de consentimento):** o registro legal do acordo de um consumidor de serviços de saúde com uma parte responsável por fazer cumprir as escolhas do consumidor, que permite ou nega a atores ou papéis identificados realizar ações que afetam o consumidor dentro de um determinado contexto, para finalidades e períodos de tempo específicos.
- **Consent Form (formulário de consentimento):** conteúdo de consentimento legível por pessoas que descreve uma ou mais ações que afetam o outorgante e que o outorgado estaria autorizado ou proibido de realizar. Inclui os termos, regras e condições relativos à autorização ou às restrições, como tempo de vigência, aplicabilidade ou escopo, finalidades de uso, obrigações e proibições que o outorgado deve cumprir. Depois que um formulário de consentimento é "executado" pelos meios exigidos pela política, como acordo verbal, assinatura física ou assinatura eletrônica/digital, ele se torna uma Consent Directive juridicamente vinculante.
- **Consent Directive Derivative (derivado de diretiva de consentimento):** conteúdo de consentimento que transmite o conjunto mínimo de informações necessário para gerenciar o fluxo de trabalho de Consent Directives, incluindo fornecer conteúdo da Consent Directive suficiente para:
  - representar uma Consent Directive
  - registrar ou indexar uma Consent Directive
  - consultar e responder sobre uma Consent Directive
  - recuperar uma Consent Directive
  - notificar entidades autorizadas sobre mudanças no status de uma Consent Directive
  - determinar as entidades autorizadas a coletar, acessar, usar ou divulgar informações sobre a Consent Directive ou sobre as informações regidas por ela.

  O conteúdo de consentimento derivado inclui os Security Labels (rótulos de segurança) que codificam as políticas de privacidade e segurança aplicáveis. Os rótulos de segurança do consentimento informam aos destinatários as medidas específicas de controle de acesso necessárias para o cumprimento.
- **Consent Statement (declaração de consentimento):** um derivado de Consent Directive tem fidelidade menor que total em relação à Consent Directive juridicamente vinculante da qual foi "transcrito". Ele fornece aos destinatários a representação completa do conteúdo de que podem precisar para fins de cumprimento e normalmente inclui uma referência a uma representação não estruturada (ou uma representação não estruturada anexada) para destinatários que precisem de uma cópia exata do acordo legal.
- **Consent Registration (registro de consentimento):** o registro legal do acordo de um consumidor de serviços de saúde com uma parte responsável por fazer cumprir as escolhas do consumidor, que permite ou nega a atores ou papéis identificados realizar ações que afetam o consumidor dentro de um determinado contexto, para finalidades e períodos de tempo específicos. Um derivado de Consent Directive que transmite o conjunto mínimo de informações necessário para registrar uma Consent Directive ativa e revogada, ou para atualizar o status do consentimento à medida que ele muda durante seu ciclo de vida.

  > Nota da tradução: no original, as duas definições aparecem coladas em uma única frase ("...periods of timeA Consent Directive derivative..."); foram mantidas as duas.
- **Consent Query/Response Types (tipos de consulta/resposta de consentimento):** o recurso FHIR Consent especifica vários parâmetros de busca, que dão suporte a muitos tipos de consulta sobre o conteúdo do recurso Consent. Há vários padrões de consulta/resposta normalmente usados para obter informações sobre o conteúdo de diretivas de consentimento, para os seguintes casos de uso:
  - Find Active Consent Directive (encontrar a diretiva de consentimento ativa): uma consulta que inclui conteúdo da diretiva suficiente para determinar se uma parte específica está autorizada a compartilhar informações regidas por uma diretiva de consentimento com outra parte específica. A resposta é:
    - "Sim", significando que ambas as partes estão autorizadas a compartilhar as informações entre si.
    - "Não", significando que o consulente autorizado não tem permissão para compartilhar com a outra parte específica.
    - "Nenhuma informação encontrada", significando que não há Consent Directive ativa na qual o consulente esteja autorizado a compartilhar as informações regidas.
  - Find Consent Directive Authorized Entities (encontrar as entidades autorizadas pela diretiva): uma consulta que inclui conteúdo da diretiva suficiente para retornar a lista de entidades com as quais o consulente está autorizado a compartilhar as informações regidas. A resposta a um consulente autorizado é a lista de entidades autorizadas com as quais ele pode compartilhar as informações regidas. A resposta a um consulente não autorizado é que "nenhuma informação foi encontrada".
  - Find Consent Directive(s) (encontrar diretivas de consentimento): uma consulta que inclui conteúdo da diretiva suficiente para retornar uma lista de metadados de Consent Directives, para que um consulente autorizado determine quais Consent Directives estão disponíveis e localize e recupere uma ou mais delas, conforme necessário.
- **Policy context (contexto de política):** quaisquer políticas organizacionais ou jurisdicionais que possam limitar as escolhas de política do consumidor e que incluem o conjunto nomeado de ações permitidas.
- **Healthcare Consumer (consumidor de serviços de saúde):** o indivíduo que estabelece seu consentimento pessoal (isto é, o consentidor). No FHIR, ele é chamado de "Patient", embora essa palavra não seja usada em todos os contextos de cuidado.

**Privacy Consent Directive (PCD)**

As políticas de privacidade definem como as informações de saúde individualmente identificáveis (IIHI) devem ser coletadas, acessadas, usadas e divulgadas. Uma Privacy Consent Directive é um registro legal do acordo de um paciente (por exemplo, um consumidor de serviços de saúde) com uma parte responsável por fazer cumprir as escolhas do paciente, que permite ou nega a atores ou papéis identificados realizar ações que afetam o paciente dentro de um determinado contexto, para finalidades e períodos de tempo específicos. Todas as diretivas de consentimento têm um contexto de política, que é qualquer conjunto de políticas organizacionais ou jurisdicionais que possa limitar as escolhas de política do consumidor e que inclui um conjunto nomeado de ações permitidas. Além disso, as Privacy Consent Directives permitem que um consumidor de serviços de saúde delegue autoridade a um tomador de decisão substituto (Substitute Decision Maker), que pode agir em nome desse indivíduo. Alternativamente, um consumidor pode redigir/publicar suas preferências de privacidade como uma Privacy Consent Directive autodeclarada.

O recurso Consent no FHIR oferece suporte a representações alternativas para expressar diretivas de consentimento de privacidade de informações de saúde interoperáveis em uma forma padrão, para a troca e a aplicação, por sistemas que enviam, intermedeiam ou recebem, de políticas de privacidade que possam ser aplicadas pelos sistemas consumidores (por exemplo, documentos digitalizados, elementos de entradas estruturadas computáveis, estruturas FHIR com representações não estruturadas opcionais anexadas ou referenciadas). Ele pode ser usado para representar a própria Privacy Consent Directive; uma Consent Statement, que representa eletronicamente uma Consent Directive; ou Consent Metadata, que é o conteúdo de consentimento mínimo necessário, derivado de uma Consent Directive, para uso na gestão do fluxo de trabalho.

### Documents (Documentos)

#### Composition

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/composition.html)

Uma Composition é a estrutura básica a partir da qual são construídos os [documentos FHIR](https://hl7.org/fhir/R4/documents.html) — bundles imutáveis com narrativa atestada. Uma única composição lógica pode estar associada a uma série de documentos derivados, cada um deles uma cópia congelada da composição.

Nota: a [EN 13606](http://en.wikipedia.org/wiki/EN_13606) usa o termo "Composition" para se referir a um único registro (commit) em um sistema de EHR e dá alguns exemplos comuns: uma composição contendo uma nota de consulta, uma nota de evolução, um laudo ou uma carta, um relatório de investigação, um formulário de prescrição ou um conjunto de observações de enfermagem à beira do leito. Usar Composition para um commit atestado no EHR é um uso válido do recurso Composition, mas, para os fins do FHIR, o usual seria fazer atualizações mais granulares, com declarações de proveniência individuais.

O [perfil Clinical Document](https://hl7.org/fhir/R4/composition-clinicaldocument.html) restringe Composition para especificar um documento clínico (correspondente ao [CDA](http://www.hl7.org/implement/standards/product_brief.cfm?product_id=7)). Veja também a [comparação com o CDA](https://hl7.org/fhir/R4/comparison-cda.html).

#### DocumentManifest

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/documentmanifest.html)

Um document manifest (manifesto de documentos) reúne um conjunto de recursos em um único pacote, com algum contexto clínico, que pode ser objeto de fluxos de trabalho como a entrega direcionada. O uso de "document" no caso do DocumentManifest abrange o escopo mais amplo de "documento", conforme definido em REST e HTTP. Esse uso não se limita ao modelo formal de "Document" usado para [documentos FHIR](https://hl7.org/fhir/R4/documents.html) ou para recursos [DocumentReference](https://hl7.org/fhir/R4/documentreference.html).

Normalmente, recursos DocumentManifest são usados em sistemas de indexação de documentos, como o [IHE XDS](http://wiki.ihe.net/index.php?title=Cross-Enterprise_Document_Sharing), conforme perfilado no [IHE Mobile access to Health Documents](http://wiki.ihe.net/index.php/Mobile_access_to_Health_Documents_(MHD)). Quando usado dessa forma, como manifesto de "documentos", o DocumentManifest aponta exclusivamente para recursos [DocumentReference](https://hl7.org/fhir/R4/documentreference.html).

Um recurso DocumentManifest pode ser usado para dar um agrupamento com contexto clínico a um conjunto mais amplo de recursos.

#### DocumentReference

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/documentreference.html)

Um recurso DocumentReference é usado para indexar um documento, uma nota clínica e outros objetos binários, a fim de torná-los disponíveis para um sistema de saúde. Um documento é uma sequência de bytes que é identificável, estabelece o seu próprio contexto (por exemplo, qual sujeito, autor etc. pode ser exibido ao usuário) e tem uma gestão de atualizações definida. O recurso DocumentReference pode ser usado com qualquer formato de documento que tenha um mime type reconhecido e que se enquadre nesta definição.

Normalmente, recursos DocumentReference são usados em sistemas de indexação de documentos, como o [IHE XDS](http://wiki.ihe.net/index.php?title=Cross-Enterprise_Document_Sharing), conforme perfilado no [IHE Mobile access to Health Documents](http://wiki.ihe.net/index.php/Mobile_access_to_Health_Documents_(MHD)).

DocumentReference são metadados que descrevem um documento, como:

- documentos [CDA](http://www.hl7.org/implement/standards/product_brief.cfm?product_id=7) em sistemas FHIR
- [documentos FHIR](https://hl7.org/fhir/R4/documents.html) armazenados em outro lugar (isto é, em um registry/repository que segue o modelo XDS)
- [documentos PDF](http://en.wikipedia.org/wiki/Portable_Document_Format), papel digitalizado e registros digitais de fax
- notas clínicas em várias formas
- arquivos de imagem (por exemplo, JPEG, GIF, TIFF)
- formatos não padronizados (por exemplo, WORD)
- outros tipos de documentos, como registros de prescrições ou de imunizações

#### CatalogEntry

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/catalogentry.html)

O recurso CatalogEntry (antes conhecido como EntryDefinition) permite especificar informações adicionais para itens que podem ser encontrados nos seguintes tipos de coleções clínicas, incluindo, mas não se limitando a:

- um formulário farmacêutico (pharmacy formulary)
- um compêndio de laboratório
- um compêndio de radiologia com os exames que podem ser pedidos
- um catálogo de prescrições de dieta e nutrição
- uma tabela-mestre de cobrança de suprimentos (supply charge master)
- um catálogo de artefatos de conhecimento de CDS (suporte à decisão clínica)

O perfil Catalog do recurso Composition é usado para organizar as entradas de catálogo.

Os catálogos são compostos por seções aninháveis que contêm entradas de catálogo. As entradas de catálogo envolvem os itens que podem ser pedidos ou selecionados em um catálogo e quaisquer outras entradas de apoio necessárias. Exemplos de informações fornecidas por CatalogEntry incluem se o status do item no catálogo é "active", "inactive", "legacy" ou "informative", ou se o item pode ser pedido no contexto deste catálogo (ou seção de catálogo); a relação entre o item e outros itens ("contains", "includes", "requires"). As entradas de catálogo também dão suporte a relações com outras entradas de catálogo, como o fato de um produto ter sido substituído por outro em um catálogo de produtos. Consulte a parte Boundaries and Relationships deste documento (na página original) para mais informações sobre o tema.

### Other (Outros)

#### Basic

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/basic.html)

**Basic** é um tipo especial de recurso. Ao contrário de todos os outros recursos, ele não corresponde a um conceito HL7 específico predefinido. Em vez disso, é um espaço reservado para qualquer conceito semelhante a um recurso que ainda não esteja definido na especificação HL7.

O recurso Basic se destina ao uso em três circunstâncias:

1. Quando um implementador precisa de um conceito de recurso que provavelmente será definido pela HL7 no futuro, mas que ainda não foi (por questões de capacidade, falta de requisitos suficientes, prioridade mais baixa etc.).
2. Quando há a necessidade de transmitir uma construção apenas narrativa que não corresponde perfeitamente a nenhum dos outros recursos, seja porque combina aspectos de vários recursos (por exemplo, Avaliação + Plano), seja porque o conteúdo permitido é flexível, de modo que o sistema não pode ter total certeza de que tipo de conteúdo pode ter sido incluído no texto narrativo.
3. Fora as circunstâncias acima, este recurso terá uso mínimo. Para manter a especificação FHIR gerenciável, ela não pode incorporar todo requisito específico de um local que possa ser necessário em alguma implementação em algum lugar. Esse conjunto de recursos provavelmente nunca será definido oficialmente pela HL7.

Há também uma quarta circunstância: um implementador deseja transmitir informações que poderiam/deveriam ser transmitidas usando um recurso padrão, mas quer representá-las em um formato personalizado, que não está alinhado com os elementos do recurso oficial. Embora este recurso fosse a forma preferida de atender a esse caso de uso, por ser pelo menos compatível no formato de transmissão, esse uso não estaria em conformidade, porque usar o recurso Basic impediria que as informações relacionadas à saúde fossem processadas, consultadas e analisadas com segurança por outros sistemas em conformidade.

Os implementadores não precisam se preocupar com em qual das três categorias o recurso desejado se encaixa. Se precisarem de um recurso e ele claramente não se encaixar em nenhum dos atualmente definidos, devem usar Basic.

#### Binary

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/binary.html)

Há situações em que é útil ou necessário tratar conteúdo binário puro usando o mesmo arcabouço dos outros recursos. Normalmente, isso acontece quando o conteúdo binário é referenciado a partir de outros recursos FHIR. Usar o mesmo arcabouço significa que os servidores, os arranjos de segurança, as bibliotecas de código etc. existentes podem tratar o conteúdo relacionado adicional. Normalmente, recursos Binary são usados para tratar conteúdos como:

- documentos [CDA](http://www.hl7.org/implement/standards/product_brief.cfm?product_id=7) (isto é, com XDS)
- documentos PDF
- imagens

Um recurso binary pode conter qualquer conteúdo, seja texto, imagem, pdf, arquivo zip etc. Esses recursos são servidos em sua forma nativa na interface REST, mas também podem ser representados em XML, JSON ou outros formatos, por exemplo quando esses recursos são incluídos em um Bundle (o que se faz quando é conveniente incluí-los diretamente na resposta, em vez de deixá-los por referência).

#### Bundle

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/bundle.html)

Uma operação comum feita com recursos é reunir uma coleção de recursos em uma única instância, com um contexto que os contém. No FHIR, isso é chamado de "bundling" (empacotar) os recursos. Esses bundles de recursos são úteis por vários motivos, incluindo:

- retornar um conjunto de recursos que atendem a determinados critérios como parte de uma operação do servidor (veja [RESTful Search](https://hl7.org/fhir/R4/http.html#search))
- retornar um conjunto de versões de recursos como parte da operação de histórico em um servidor (veja [History](https://hl7.org/fhir/R4/http.html#history))
- enviar um conjunto de recursos como parte de uma troca de mensagens (veja [Messaging](https://hl7.org/fhir/R4/messaging.html))
- agrupar um conjunto autocontido de recursos para funcionar como uma coleção intercambiável e persistível, com integridade clínica — por exemplo, um documento clínico (veja [Documents](https://hl7.org/fhir/R4/documents.html))
- criar/atualizar/excluir um conjunto de recursos em um servidor como uma única operação (inclusive como uma única transação atômica) (veja [Transactions](https://hl7.org/fhir/R4/http.html#transaction))
- armazenar uma coleção de recursos

#### Linkage

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/linkage.html)

Este recurso permite afirmar vínculos entre várias instâncias de recursos (geralmente do mesmo tipo) que se referem aos mesmos objetos de negócio subjacentes. Por exemplo: vários registros Condition que se referem ao mesmo problema/questão de um Patient; vários registros AllergyIntolerance que se referem à mesma suscetibilidade a reação; vários registros Patient, Practitioner e/ou RelatedPerson que se referem ao mesmo ser humano ou animal.

O FHIR dá suporte a um processo de compartilhamento de registros eletrônicos. É comum existirem vários registros que tratam do mesmo fenômeno do mundo real. Isso pode resultar de informações registradas por sistemas diferentes, ou de informações registradas em um único sistema por usuários diferentes (seja deliberadamente, para representar perspectivas distintas, seja acidentalmente, quando um novo registro é criado em vez de atualizar um existente). Esses vários registros podem ser chamados de registros "duplicados", mas, na prática, muitas vezes não são realmente "duplicados", pois os dados representados (e o histórico dos registros) serão pelo menos um pouco distintos.

Em alguns casos, a solução depois de identificar duplicatas é descontinuar um dos registros (por exemplo, mudando o status para "Entered in Error") e mover todas as informações relevantes para o registro que sobrevive. Em outros casos, o recurso pode permitir estabelecer um vínculo diretamente entre os recursos. No entanto, em alguns casos, os dois registros podem precisar sobreviver, ou pode haver o desejo de continuar mantendo os dois recursos, talvez porque estejam em servidores diferentes ou tenham "donos" diferentes. O recurso **Linkage** se destina a atender a esse caso de uso.

#### MessageHeader

**Maturidade:** 4 · [Página R4](https://hl7.org/fhir/R4/messageheader.html)

O recurso MessageHeader é definido para dar suporte a [Messaging using FHIR resources](https://hl7.org/fhir/R4/messaging.html). O uso principal do recurso MessageHeader é quando mensagens são trocadas. No entanto, como um recurso que pode ser usado com o arcabouço RESTful, o MessageHeader tem o endpoint normal de recurso ([base-url]/MessageHeader), que é usado para gerenciar um conjunto de recursos de mensagens estáticas. Isso poderia ser usado para disponibilizar um arquivo de mensagens passadas. **Criar ou atualizar recursos de mensagem dessa forma não representa a ocorrência real de nenhum evento, nem pode disparar nenhuma lógica associada ao evento real.** Serve apenas para gerenciar um conjunto de recursos de mensagem.

#### OperationOutcome

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/operationoutcome.html)

Operation outcomes (resultados de operação) são conjuntos de mensagens de erro, aviso e informação que fornecem informações detalhadas sobre o resultado de uma operação do sistema que foi tentada. Eles são fornecidos como resposta direta do sistema, ou como componente de uma, e informam o resultado da operação.

O recurso OperationOutcome é usado nas seguintes circunstâncias:

- quando uma [interação RESTful](https://hl7.org/fhir/R4/http.html#operations) ou uma [operação](https://hl7.org/fhir/R4/operations.html) falha
- como resposta a uma [operação de validação](https://hl7.org/fhir/R4/http.html#validate), para informar o resultado
- como parte da resposta a uma mensagem, geralmente quando a mensagem não foi processada corretamente
- como resposta a um batch/transaction, quando solicitado
- como parte da resposta em Bundle de uma busca, contendo informações sobre a busca

#### Parameters

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/parameters.html)

Este recurso é um recurso não persistido, usado para passar informações para uma [operação](https://hl7.org/fhir/R4/operations.html) e receber informações de volta dela.

#### Subscription

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/subscription.html)

Depois que uma subscription (assinatura) é criada, quaisquer recursos recém-criados ou atualizados que atendam aos critérios do recurso fazem com que uma notificação seja enviada pelo canal fornecido. Os critérios são strings de [Search](https://hl7.org/fhir/R4/search.html) que têm a mesma interpretação que teriam se fossem acrescentadas à URL base e enviadas pela API REST. Observe que os critérios de busca são aplicados ao novo valor do recurso. A consequência disso é que não há notificação quando um recurso é excluído, nem quando um recurso é atualizado de modo que deixa de atender aos critérios.

O servidor pode enviar notificações sem nenhuma informação sobre o recurso correspondente, ou com o recurso inteiro.

São suportados vários tipos diferentes de canais:

- **rest-hook**: é feito um POST para a URL identificada no recurso Subscription. Se a subscription pedir que o recurso inteiro seja incluído, a URL é interpretada como a base do serviço
- **websocket**: uma mensagem PING é enviada para a URI designada
- **email/sms**: uma notificação é enviada para o endereço de e-mail ou número de SMS indicado
- **message**: o recurso é enviado como uma [mensagem](https://hl7.org/fhir/R4/messaging.html) para a aplicação identificada na URI

Veja abaixo (na página original) mais discussão sobre os vários canais. Observe que enviar o recurso inteiro cria preocupações de segurança que devem ser gerenciadas pelo servidor.

Subscriptions são recursos ativos; um servidor só pode aceitar uma subscription se for executar o canal especificado para quaisquer recursos recebidos posteriormente. A subscription deixa de estar ativa quando é excluída do servidor.

---

## Base

### Individuals (Indivíduos)

#### Patient

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/patient.html)

Este recurso abrange dados sobre pacientes e animais envolvidos em uma ampla gama de atividades relacionadas à saúde, incluindo:

- atividades curativas
- cuidados psiquiátricos
- serviços sociais
- cuidados na gravidez
- enfermagem e moradia assistida
- serviços de nutrição
- acompanhamento de dados pessoais de saúde e de exercícios

Os dados do recurso abrangem as informações sobre "quem" é o paciente: seus atributos se concentram nas informações demográficas necessárias para apoiar os procedimentos administrativos, financeiros e logísticos. Um registro de Patient geralmente é criado e mantido por cada organização que presta cuidados a um paciente. Um paciente ou animal que recebe cuidados em várias organizações pode, portanto, ter suas informações presentes em vários recursos Patient.

Nem todos os conceitos estão incluídos no recurso base (como raça, etnia, status de doador de órgãos, nacionalidade etc.), mas podem ser encontrados em [perfis](https://hl7.org/fhir/R4/patient-profiles.html) definidos para jurisdições específicas (por exemplo, o US Meaningful Use Program) ou em [extensões padrão](https://hl7.org/fhir/R4/patient-extensions.html). Esses campos variam muito entre jurisdições e muitas vezes têm nomes e value sets diferentes para conceitos semelhantes, mas não são semelhantes o suficiente para poderem ser mapeados e trocados.

Este recurso é referenciado por [Annotation](https://hl7.org/fhir/R4/datatypes.html#Annotation), [Signature](https://hl7.org/fhir/R4/datatypes.html#Signature), [Account](https://hl7.org/fhir/R4/account.html#Account), [AdverseEvent](https://hl7.org/fhir/R4/adverseevent.html#AdverseEvent), [AllergyIntolerance](https://hl7.org/fhir/R4/allergyintolerance.html#AllergyIntolerance), [Appointment](https://hl7.org/fhir/R4/appointment.html#Appointment), [AppointmentResponse](https://hl7.org/fhir/R4/appointmentresponse.html#AppointmentResponse), [AuditEvent](https://hl7.org/fhir/R4/auditevent.html#AuditEvent), [Basic](https://hl7.org/fhir/R4/basic.html#Basic), [BiologicallyDerivedProduct](https://hl7.org/fhir/R4/biologicallyderivedproduct.html#BiologicallyDerivedProduct), [BodyStructure](https://hl7.org/fhir/R4/bodystructure.html#BodyStructure), [CarePlan](https://hl7.org/fhir/R4/careplan.html#CarePlan), [CareTeam](https://hl7.org/fhir/R4/careteam.html#CareTeam), [ChargeItem](https://hl7.org/fhir/R4/chargeitem.html#ChargeItem), [Claim](https://hl7.org/fhir/R4/claim.html#Claim), [ClaimResponse](https://hl7.org/fhir/R4/claimresponse.html#ClaimResponse), [ClinicalImpression](https://hl7.org/fhir/R4/clinicalimpression.html#ClinicalImpression), [Communication](https://hl7.org/fhir/R4/communication.html#Communication), [CommunicationRequest](https://hl7.org/fhir/R4/communicationrequest.html#CommunicationRequest), [Composition](https://hl7.org/fhir/R4/composition.html#Composition), [Condition](https://hl7.org/fhir/R4/condition.html#Condition), [Consent](https://hl7.org/fhir/R4/consent.html#Consent), [Contract](https://hl7.org/fhir/R4/contract.html#Contract), [Coverage](https://hl7.org/fhir/R4/coverage.html#Coverage), [CoverageEligibilityRequest](https://hl7.org/fhir/R4/coverageeligibilityrequest.html#CoverageEligibilityRequest), [CoverageEligibilityResponse](https://hl7.org/fhir/R4/coverageeligibilityresponse.html#CoverageEligibilityResponse), [DetectedIssue](https://hl7.org/fhir/R4/detectedissue.html#DetectedIssue), [Device](https://hl7.org/fhir/R4/device.html#Device), [DeviceRequest](https://hl7.org/fhir/R4/devicerequest.html#DeviceRequest), [DeviceUseStatement](https://hl7.org/fhir/R4/deviceusestatement.html#DeviceUseStatement), [DiagnosticReport](https://hl7.org/fhir/R4/diagnosticreport.html#DiagnosticReport), [DocumentManifest](https://hl7.org/fhir/R4/documentmanifest.html#DocumentManifest), [DocumentReference](https://hl7.org/fhir/R4/documentreference.html#DocumentReference), [Encounter](https://hl7.org/fhir/R4/encounter.html#Encounter), [EnrollmentRequest](https://hl7.org/fhir/R4/enrollmentrequest.html#EnrollmentRequest), [EpisodeOfCare](https://hl7.org/fhir/R4/episodeofcare.html#EpisodeOfCare), [ExplanationOfBenefit](https://hl7.org/fhir/R4/explanationofbenefit.html#ExplanationOfBenefit), [FamilyMemberHistory](https://hl7.org/fhir/R4/familymemberhistory.html#FamilyMemberHistory), [Flag](https://hl7.org/fhir/R4/flag.html#Flag), [Goal](https://hl7.org/fhir/R4/goal.html#Goal), [Group](https://hl7.org/fhir/R4/group.html#Group), [GuidanceResponse](https://hl7.org/fhir/R4/guidanceresponse.html#GuidanceResponse), [ImagingStudy](https://hl7.org/fhir/R4/imagingstudy.html#ImagingStudy), [Immunization](https://hl7.org/fhir/R4/immunization.html#Immunization), [ImmunizationEvaluation](https://hl7.org/fhir/R4/immunizationevaluation.html#ImmunizationEvaluation), [ImmunizationRecommendation](https://hl7.org/fhir/R4/immunizationrecommendation.html#ImmunizationRecommendation), [Invoice](https://hl7.org/fhir/R4/invoice.html#Invoice), [List](https://hl7.org/fhir/R4/list.html#List), [MeasureReport](https://hl7.org/fhir/R4/measurereport.html#MeasureReport), [Media](https://hl7.org/fhir/R4/media.html#Media), [MedicationAdministration](https://hl7.org/fhir/R4/medicationadministration.html#MedicationAdministration), [MedicationDispense](https://hl7.org/fhir/R4/medicationdispense.html#MedicationDispense), [MedicationRequest](https://hl7.org/fhir/R4/medicationrequest.html#MedicationRequest), [MedicationStatement](https://hl7.org/fhir/R4/medicationstatement.html#MedicationStatement), [MolecularSequence](https://hl7.org/fhir/R4/molecularsequence.html#MolecularSequence), [NutritionOrder](https://hl7.org/fhir/R4/nutritionorder.html#NutritionOrder), [Observation](https://hl7.org/fhir/R4/observation.html#Observation), ele mesmo, [Person](https://hl7.org/fhir/R4/person.html#Person), [Procedure](https://hl7.org/fhir/R4/procedure.html#Procedure), [Provenance](https://hl7.org/fhir/R4/provenance.html#Provenance), [QuestionnaireResponse](https://hl7.org/fhir/R4/questionnaireresponse.html#QuestionnaireResponse), [RelatedPerson](https://hl7.org/fhir/R4/relatedperson.html#RelatedPerson), [RequestGroup](https://hl7.org/fhir/R4/requestgroup.html#RequestGroup), [ResearchSubject](https://hl7.org/fhir/R4/researchsubject.html#ResearchSubject), [RiskAssessment](https://hl7.org/fhir/R4/riskassessment.html#RiskAssessment), [Schedule](https://hl7.org/fhir/R4/schedule.html#Schedule), [ServiceRequest](https://hl7.org/fhir/R4/servicerequest.html#ServiceRequest), [Specimen](https://hl7.org/fhir/R4/specimen.html#Specimen), [SupplyDelivery](https://hl7.org/fhir/R4/supplydelivery.html#SupplyDelivery), [SupplyRequest](https://hl7.org/fhir/R4/supplyrequest.html#SupplyRequest), [Task](https://hl7.org/fhir/R4/task.html#Task) e [VisionPrescription](https://hl7.org/fhir/R4/visionprescription.html#VisionPrescription).

#### Practitioner

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/practitioner.html)

Practitioner abrange todos os indivíduos que participam do processo de cuidado à saúde e de serviços relacionados à saúde como parte de suas responsabilidades formais, e este recurso é usado para atribuir atividades e responsabilidades a esses indivíduos. Os profissionais (practitioners) incluem (mas não se limitam a):

- médicos, dentistas, farmacêuticos
- assistentes médicos (physician assistants), enfermeiros, escribas
- parteiras, nutricionistas, terapeutas, optometristas, paramédicos
- técnicos médicos, cientistas de laboratório, técnicos em próteses, técnicos em radiologia
- assistentes sociais, cuidadores domiciliares profissionais, voluntários oficiais
- recepcionistas que fazem o cadastro de pacientes
- pessoal de TI que mescla ou desfaz a mescla de registros de pacientes
- animal de serviço (por exemplo, um cão designado para uma ala, capaz de detectar câncer em pacientes)

#### PractitionerRole

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/practitionerrole.html)

PractitionerRole abrange o registro do local e dos tipos de serviço que os profissionais (Practitioners) podem prestar para uma organização.

As propriedades role, specialty, telecom de Location e HealthcareService podem ser repetidas, se necessário, em outras instâncias de PractitionerRole. Alguns sistemas registram uma coleção de valores de serviço para um único local; outros registram um único serviço e a lista de locais em que ele está disponível. Ambas são opções aceitáveis para representar esses dados. Quando a disponibilidade, o telecom ou outros detalhes não forem os mesmos em todos os healthcare services ou locais, deve ser criada uma instância separada de PractitionerRole.

#### RelatedPerson

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/relatedperson.html)

Os RelatedPersons normalmente têm uma relação pessoal, ou uma relação profissional não específica da área da saúde, com o paciente. Um recurso RelatedPerson é usado principalmente para a atribuição de informações, já que RelatedPersons costumam ser uma fonte de informações sobre o paciente. Para guardar informações sobre pessoas para fins de contato de um paciente, use o elemento Contact do Patient. Alguns indivíduos podem servir tanto como contato do paciente quanto como RelatedPerson.

Exemplos de RelatedPersons:

- a esposa ou o marido do paciente
- parentes ou amigos do paciente
- um vizinho que leva o paciente ao hospital
- o dono ou treinador de um cavalo
- o advogado ou o tutor legal do paciente
- um cão-guia

#### Person

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/person.html)

O recurso Person serve como um recurso de vinculação que pode fornecer um conjunto de referência de dados demográficos comuns para um indivíduo (humano ou animal) em vários papéis. Esse vínculo pode ser direto, para recursos FHIR específicos de um papel (Patient, Practitioner e RelatedPerson), localizados no mesmo sistema/aplicação FHIR ou possivelmente em sistemas distintos, ou indireto, por meio do uso de identificadores de negócio.

O recurso Person pode ser usado em muitas situações/contextos, incluindo:

- Um conjunto de dados demográficos que pode ser usado para coordenar a manutenção dessas informações desnormalizadas entre profissionais, pacientes e/ou pessoas relacionadas. *Por exemplo: vincular entre si recursos conhecidos de tipos diferentes dentro de um sistema.*
- Um índice mestre de pessoas (Master Person Index) estadual ou de uma rede. *Por exemplo: um índice de identificadores nacionais ou uma lista de membros/assinantes de uma rede.*
- Um registro central que vincula recursos de paciente de vários servidores, indicando que todos correspondem ao mesmo indivíduo. *Por exemplo: dentro de uma grande organização com muitos sistemas, poder vincular os vários registros sem ter que modificar as informações de origem com links externos.*
- Um apoio a softwares de monitoramento de acesso capazes de afirmar quais registros de profissional, paciente e pessoa relacionada correspondem ao mesmo ser humano, para ajudar a detectar consultas indevidas. *Por exemplo: afirmar que o Patient A é o mesmo indivíduo que o RelatedPerson B, que é parente do Patient C, que também é o Practitioner D. Assim, os acessos do Practitioner D aos registros do Patient A devem ser examinados com cuidado.*
- Registro(s) local(is) em um dispositivo móvel que listam links para recursos de paciente em servidores remotos. *Por exemplo: um aplicativo de celular que guarda referências aos hospitais aos quais o usuário tem acesso.*

**Nota:** o recurso Person é uma funcionalidade avançada. Muitos sistemas não têm uma forma de relacionar informações entre tipos de recursos, ou entre sistemas, especialmente de Patient para Practitioner, e por isso podem não implementar essa funcionalidade. Alguns têm formas de relacionar os tipos de recurso Patient e RelatedPerson. O FHIR também consegue fazer isso sem o recurso Person, usando a propriedade Patient.link [(como mostrado no exemplo de relação entre mãe e recém-nascido)](https://hl7.org/fhir/R4/patient.html#maternity).

#### Group

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/group.html)

**Casos de uso**

O recurso Group é usado de uma de duas formas:

1. Para definir um grupo de pessoas, animais, dispositivos etc. específicos que está sendo acompanhado, examinado ou referenciado de outra forma como parte de atividades relacionadas à saúde.
2. Para definir um conjunto de pessoas, animais, dispositivos etc. *possíveis*, que são de interesse para alguma atividade futura pretendida relacionada à saúde.

Exemplos do primeiro caso incluem sessões de terapia ou tratamento em grupo, entidades expostas acompanhadas como parte da saúde pública etc. O segundo caso pode ser usado para definir os sujeitos esperados de um estudo clínico.

Os dois casos de uso são tratados por um único recurso porque os elementos de dados registrados tendem a ser semelhantes.

### Entities #1 (Entidades nº 1)

#### Organization

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/organization.html)

Este recurso pode ser usado em um registro compartilhado de contatos e outras informações de várias organizações, ou pode ser usado apenas como apoio para outros recursos que precisam referenciar organizações, talvez como um [documento](https://hl7.org/fhir/R4/documents.html), uma [mensagem](https://hl7.org/fhir/R4/messaging.html) ou como um recurso [contido](https://hl7.org/fhir/R4/references.html#contained). Se for usada a abordagem de registro, é perfeitamente possível que existam vários registros, cada um tratando de tipos ou níveis diferentes de organização.

#### OrganizationAffiliation

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/organizationaffiliation.html)

Uma relação entre 2 organizações ao longo de um período de tempo, em que as entidades são entidades de negócio separadas. A relação pode incluir, opcionalmente, detalhes de locais/serviços da organização participante.

O OrganizationAffiliation permite definir relações não hierárquicas entre organizações. Por exemplo:

- Uma organização pode prestar serviços a outra organização. *Por exemplo: uma agência que fornece pessoal temporário, um serviço de radiologia, um laboratório de diagnóstico, serviços de alimentação, serviços de cuidado comunitário etc.*
- Duas ou mais organizações podem formar uma parceria ou joint venture.
- Uma organização pode ser membro de uma associação, sem pertencer a ela. *Por exemplo: um hospital é membro da American Hospital Association; um hospital é membro de uma rede de troca de informações de saúde.*

#### HealthcareService

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/healthcareservice.html)

O recurso HealthcareService é usado para descrever um único serviço de saúde, ou uma categoria de serviços, prestado por uma organização em um local. O local dos serviços pode ser virtual, como nos serviços de telemedicina.

Exemplos comuns de recursos HealthcareService:

- profissões de saúde aliadas (Allied Health)
- neuropsicólogo clínico
- serviço de podologia
- serviços de emergência do Hospital de Smallville
- cuidados de descanso (respite care) prestados em uma casa de repouso ou albergue
- serviço de aconselhamento telefônico em crises 24 horas
- serviços de informação, orientação e/ou encaminhamento; deficiência, telecomunicações
- serviços de telessaúde rural
- hospital em casa (hospital in the home)
- táxis Yellow Cabs
- farmácia
- reabilitação ativa
- apoio social
- aconselhamento sobre drogas e/ou álcool
- programas diurnos, serviços de treinamento e apoio a adultos
- psicólogos consultores e/ou serviços de psicologia
- hidroterapia em grupo
- serviço de manutenção residencial Little River

*Recursos HealthcareService não representam serviços relacionados a computação (não se trata de SOA).*

Exemplos de uso de recursos HealthcareService:

- diretório nacional de serviços — com foco no consumidor
- diretório nacional de serviços — buscas de encaminhamento por profissionais
- portal do cliente de uma organização — para localizar serviços / marcar consultas
- catálogo de endereços de serviços para encaminhamentos, *incluindo referências a Questionnaires para as avaliações exigidas como parte do encaminhamento*
- diretório interno de uma rede de saúde, *usado para acompanhar os serviços disponíveis oferecidos internamente e também os oferecidos por parceiros de negócio. Essas informações também podem incluir informações de custo.*

#### Endpoint

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/endpoint.html)

Um endpoint descreve os detalhes técnicos de um local ao qual se pode conectar para a entrega/recuperação de informações. São necessárias informações suficientes para garantir que uma conexão possa ser feita com segurança e que os dados adequados sejam transmitidos, conforme definido pelo dono do endpoint. Esta não é uma descrição dos detalhes do sistema atual, como a encontrada em [CapabilityStatement](https://hl7.org/fhir/R4/capabilitystatement.html), mas de outro sistema (potencialmente externo). Podem ser serviços hospedados localmente, serviços regionais ou serviços nacionais.

Esses recursos normalmente são usados para identificar onde localizar os detalhes de endpoint para:

- Questionnaires: para onde enviar as informações (atualmente uma extensão do SDC, só com o endereço)
- ValueSet: onde podem ser encontrados os serviços de terminologia relacionados (quando não são locais)
- Subscription: o destino para onde enviar os dados assinados (ou de onde buscá-los)
- Messaging: (atualmente definido no MessageHeader, mas apenas como endereço)
- Encaminhamentos (referrals): para onde enviar pedidos de encaminhamento (vinculados aos recursos de diretório de serviços — Organization/Location/Practitioner/HealthcareService)
- Encaminhamentos — modelos: onde localizar modelos de encaminhamento (Questionnaires) (vinculados aos recursos de diretório de serviços — Organization/Location/Practitioner/HealthcareService)
- CarePlans: onde um CarePlan compartilhado pode ser encontrado
- Agendamento: onde consultar para descobrir agendas/informações de disponibilidade (vinculado aos recursos de diretório de serviços — Organization/Location/Practitioner/HealthcareService)
- Agendamento: onde consultar para enviar pedidos de marcação (vinculado aos recursos de diretório de serviços — Organization/Location/Practitioner/HealthcareService)
- Patient/Person: localização dos índices mestres de pacientes/pessoas
- Diretórios de prestadores de serviço: localização de diretórios relacionados (pai/filho/federados)
- DICOM/imagem: localização de onde consultar conteúdo de imagens e metadados (QIDO-RS, WADO-RS ou WADO-URI)

#### Location

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/location.html)

Uma Location inclui tanto locais incidentais (um lugar usado para atendimento de saúde sem designação ou autorização prévia) quanto locais dedicados e formalmente designados. Os locais podem ser privados, públicos, móveis ou fixos, e variam desde pequenos freezers até prédios inteiros de hospitais ou estacionamentos.

Exemplos de Locations:

- prédio, ala, corredor, quarto ou leito
- clínica móvel
- freezer, incubadora
- veículo ou elevador
- casa, galpão ou garagem
- rua, vaga de estacionamento, parque
- ambulância (genérica)
- ambulância (específica)
- casa do paciente (genérica)
- jurisdição

Esses locais não se destinam a cobrir locais no corpo do paciente onde algo ocorreu (isto é, a perna quebrada de um paciente), mas podem perfeitamente cobrir o local onde o paciente quebrou a perna (o parquinho).

### Entities #2 (Entidades nº 2)

#### Substance

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/substance.html)

Este recurso permite representar um material. O recurso pode ser usado para representar um tipo de substância — por exemplo, uma formulação comumente usada para tratar pacientes — ou pode ser usado para descrever uma embalagem específica de uma substância conhecida (por exemplo, frasco, pote, pacote).

A composição do material pode ser especificada em termos de uma mistura de outros materiais, inclusive com quantidades precisas, se necessário.

#### BiologicallyDerivedProduct

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/biologicallyderivedproduct.html)

**Nota de uso experimental (Trial-Use): este conteúdo é preliminar e não passou pela revisão adequada dos grupos de trabalho competentes.**

Uma substância material originada de uma entidade biológica, destinada a ser transplantada ou infundida em outra entidade biológica (possivelmente a mesma).

Exemplos incluem:

- células-tronco hematopoéticas (extração de medula óssea, de sangue periférico ou de sangue de cordão umbilical)
- sangue (total, células extraídas, plasma etc.)
- órgãos
- tecidos (válvulas suínas, pele, tecido cardíaco bovino etc.)
- células manipuladas (por exemplo, células CAR-T)

O fluxo de trabalho que usa este recurso (por exemplo, pedido, administração) deve ser discutido e implementado de forma consistente com o modo como outros recursos semelhantes são tratados (por exemplo, device, medication).

#### Device

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/device.html)

Este recurso é um recurso administrativo que acompanha instâncias individuais de um dispositivo e sua localização. Ele é referenciado por outros recursos para registrar qual dispositivo realizou uma ação, como um procedimento ou uma observação; é referenciado ao prescrever e dispensar dispositivos para uso do paciente ou ao pedir suprimentos; e é usado para registrar e transmitir informações de Unique Device Identifier (UDI — identificador único de dispositivo) sobre um dispositivo, como o implante de um paciente.

#### DeviceMetric

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/devicemetric.html)

O recurso DeviceMetric descreve propriedades estáticas obrigatórias que caracterizam uma medição de biossinal direta ou derivada, quantitativa ou qualitativa, uma configuração ou um cálculo produzido por um dispositivo médico. O recurso DeviceMetric também pode ser usado para descrever propriedades não estáticas, mas muito relevantes para a métrica, como o status da métrica, a hora e o tipo da última calibração, o modo de medição, a cor, o link de referência para o DeviceComponent pai ao qual ela pertence e quaisquer capacidades que a métrica ofereça (por exemplo: definir o rótulo da métrica).

Nota:

No escopo inicial, este recurso DeviceMetric só se aplica para descrever um único nó de métrica na árvore de contenção produzida pelo context scanner em qualquer dispositivo médico que implemente o padrão ISO/IEEE 11073 ou derive dele.

### Workflow (Fluxo de trabalho)

#### Task

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/task.html)

Um recurso Task descreve uma atividade que pode ser realizada e acompanha o estado de conclusão dessa atividade. É uma representação de que uma atividade deve ser iniciada ou já foi iniciada e, por fim, representa a conclusão bem-sucedida ou malsucedida dessa atividade.

Observe que há uma variedade de processos associados à criação e ao processamento de pedidos. Alguns pedidos podem ser tratados imediatamente por sistemas automatizados, mas a maioria exige ações no mundo real por uma ou mais pessoas. Alguns pedidos só podem ser processados quando outras ações do mundo real acontecem, como o paciente se apresentar para que a ação possa de fato ser realizada. Muitas vezes, essas dependências do mundo real estão apenas implícitas nos detalhes do pedido.

#### Appointment

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/appointment.html)

Recursos Appointment são usados para fornecer informações sobre um encontro planejado, que pode estar no futuro ou no passado. O recurso descreve apenas um único encontro; uma série de visitas repetidas exigiria a criação de vários recursos Appointment, um para cada ocorrência. Exemplos incluem uma cirurgia agendada, um retorno de uma consulta clínica, uma teleconferência agendada entre clínicos para discutir um caso, a reserva de um equipamento de diagnóstico para um uso específico etc. A visita agendada por um appointment pode ser presencial ou remota (por telefone, videoconferência etc.). O que importa é que o tempo e o uso de um ou mais indivíduos, locais e/ou equipamentos estão sendo total ou parcialmente reservados por um período designado.

Esta definição parte dos conceitos de agendamento em um ambiente clínico e também os estende para serem relevantes no espaço da saúde comunitária, e para facilitar a exposição a outros padrões de agendamento/calendário amplamente usados fora da saúde.

**O fluxo básico para criar um agendamento**

- **Descoberta/endereçamento**

  Antes que um agendamento possa ser feito, é preciso determinar os detalhes de endereço/endpoint do recurso com o qual queremos agendar. Isso muitas vezes se baseia no tipo de serviço de saúde e em quaisquer informações de formatação que indiquem como fazer o pedido. Normalmente, isso é tratado pelo recurso Schedule.

- **Verificar a disponibilidade na agenda (opcional)**

  Este passo opcional permite verificar quaisquer horários disponíveis existentes (recursos [Slot](https://hl7.org/fhir/R4/slot.html) associados a um [Schedule](https://hl7.org/fhir/R4/schedule.html) selecionado) que possam ser reservados. O fato de um horário ser indicado como disponível não garante que o agendamento possa ser feito. O sistema de reservas que vai processar o pedido pode tomar outras decisões qualificadoras para determinar se o agendamento pode ser feito, como permissões, avaliações, disponibilidade de outros recursos etc.

  Este passo é opcional, pois a criação do agendamento nunca é uma ação garantida. Mas, ao fazer essa verificação de disponibilidade, você aumenta as chances de fazer uma reserva com sucesso.

- **Fazer o pedido de agendamento**

  Quando um agendamento é necessário, o solicitante cria um novo recurso Appointment com Appointment.status="proposed". Todos os participantes incluídos (opcionais ou obrigatórios) devem ter status="needs-action", para permitir filtrar e exibir os agendamentos aos usuários participantes, que aceitam ou rejeitam pedidos novos e atualizados. Com base nas regras de negócio internas do sistema, certos status podem ser atualizados automaticamente, por exemplo: "rejeitar porque o participante solicitado está de férias" ou "este tipo de usuário não tem permissão para solicitar esses agendamentos específicos".

- **Responder ao pedido**

  O processo de resposta é feito simplesmente pela pessoa/sistema que trata os pedidos, atualizando os status dos participantes no agendamento conforme necessário. Se houver vários sistemas envolvidos, eles criarão entradas AppointmentResponse com os status desejados.

  Depois que todos os participantes tiverem seu status de participação criado/atualizado (e o sistema principal marcar os registros de participantes do agendamento com os status dos AppointmentResponse), o status geral do Appointment é atualizado.

- **Verificar o status geral (solicitante)**

  O solicitante (organizador) do agendamento verifica o status geral do agendamento (e das respostas, quando aplicável) usando técnicas de publicação/assinatura (pub-sub) do FHIR.

  Quando os status dos participantes indicarem que é necessário reagendar, o processo pode começar de novo, com outros sistemas respondendo a um novo conjunto de horários.

- **Colocar o agendamento em lista de espera (opcional)**

  Este passo opcional permite criar um agendamento em lista de espera. Isso pode acontecer quando um agendamento precisa ser marcado em um horário que não é o ideal para o paciente, por falta de horários disponíveis. Nesse fluxo, haveria dois agendamentos: o agendamento marcado no horário atualmente disponível e o agendamento em lista de espera, com um requestedPeriod que abrange o período que o paciente preferiria, caso novos horários fiquem disponíveis.

  Se novos horários ficarem disponíveis durante o requestedPeriod, o sistema de agendamento, ou a equipe da organização que faz o agendamento, pode avisar o paciente de que há um novo horário disponível. Se o paciente quiser, o agendamento em lista de espera é então marcado naquele horário específico, e o agendamento marcado anteriormente é cancelado. O processo de negócio específico para avisar os pacientes sobre nova disponibilidade não é especificado e cabe ao sistema implementador defini-lo.

**Há 2 fluxos típicos que ocorrem com agendamentos**

- **Estilo Outlook — comunitário**

  Esses tipos de pedido normalmente são tratados selecionando um horário específico em uma lista de horários disponíveis e, então, fazendo o pedido para aquele horário.

- **Agendamento hospitalar — clínico**

  O agendamento clínico costuma ser muito mais complexo em seus requisitos e processamento. Muitas vezes envolve verificar várias disponibilidades em vários sistemas e coordenar horários com outros sistemas internos, não apenas os expostos pelos recursos Slot.

  Deve-se considerar situações em que o agendamento precisa ser tratado mais como um processo de fila.

**Nota de implementação:** este tipo de agendamento clínico não foi coberto especificamente por esta definição do recurso Appointment (e de outros recursos relacionados); no entanto, se você quiser contribuir com a modificação deste recurso para cobrir esses casos de uso, entre em contato com o grupo de trabalho HL7 Patient Administration.

#### AppointmentResponse

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/appointmentresponse.html)

Recursos Appointment são usados para fornecer informações sobre um encontro planejado, que pode estar no futuro ou no passado. Eles podem ser para um único encontro ou para uma série de visitas repetidas. Exemplos incluem uma cirurgia agendada, um retorno de uma consulta clínica, uma teleconferência agendada entre clínicos para discutir um caso, a reserva de um equipamento de diagnóstico para um uso específico etc. A visita agendada por um appointment pode ser presencial ou remota (por telefone, videoconferência etc.). O que importa é que o tempo e o uso de um ou mais indivíduos, locais e/ou equipamentos estão sendo total ou parcialmente reservados por um período designado.

Esta definição parte dos conceitos de agendamento em um ambiente clínico e também os estende para serem relevantes no espaço da saúde comunitária, e também para facilitar a exposição a outros padrões de agendamento/calendário amplamente usados fora da saúde.

**O fluxo básico para criar um agendamento**

- **Fazer o pedido de agendamento**

  Quando um agendamento é necessário, o solicitante cria um novo recurso Appointment com Appointment.status="proposed". Todos os participantes incluídos (opcionais ou obrigatórios) devem ter status="needs-action", para permitir filtrar e exibir os agendamentos aos usuários participantes, que aceitam ou rejeitam pedidos novos e atualizados. Com base nas regras de negócio internas do sistema, certos status podem ser atualizados automaticamente, por exemplo: "rejeitar porque o participante solicitado está de férias" ou "este tipo de usuário não tem permissão para solicitar esses agendamentos específicos".

- **Responder ao pedido**

  O processo de resposta é feito simplesmente pela pessoa/sistema que trata os pedidos, atualizando os status dos participantes conforme necessário. Se houver vários sistemas envolvidos, eles criarão entradas AppointmentResponse com os status desejados.

  Depois que todos os participantes tiverem seu status de participação criado/atualizado (e o sistema principal marcar os registros de participantes do agendamento com os status dos AppointmentResponse), o status geral do Appointment é atualizado.

Este recurso é referenciado por [ImagingStudy](https://hl7.org/fhir/R4/imagingstudy.html#ImagingStudy).

#### Schedule

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/schedule.html)

Recursos Schedule fornecem um contêiner para horários (time-slots) que podem ser reservados por meio de um appointment. Ele fornece a janela de tempo (period) para a qual os slots são definidos e que tipo de agendamento pode ser reservado. O schedule não fornece nenhuma informação sobre agendamentos reais. Essa separação ajuda muito quando o acesso aos agendamentos não seria permitido por motivos de segurança ou privacidade, mas ainda é preciso determinar se um agendamento pode estar disponível.

Nota: um schedule não é usado para a administração de medicamentos; para isso deve ser usado o tipo de dado [Timing](https://hl7.org/fhir/R4/datatypes.html#Timing).

**Contexto**

Um schedule controla as datas e os horários disponíveis para a realização de um serviço e/ou o uso de um recurso. Um schedule se aplica a um serviço ou recurso, já que cada serviço ou recurso pode ser reservado independentemente dos outros. Se dois ou mais serviços, pessoas, locais ou coisas não puderem ser reservados independentemente uns dos outros, eles são considerados uma única atividade ou recurso.

Um schedule é formado por slots de tempo durante os quais o serviço ou recurso controlado está potencialmente disponível para prestação ou uso. Os slots são classificados como abertos (open), reservados (booked) ou bloqueados (blocked). Um slot aberto em um schedule indica que o serviço ou recurso está disponível para prestação ou uso durante aquele período. Um slot reservado indica que o serviço ou recurso não está disponível durante o período, porque um agendamento foi marcado. Um slot bloqueado indica que um serviço ou recurso está indisponível por motivos que não são um agendamento marcado.

O análogo não automatizado, do mundo real, do schedule descrito acima é uma agenda de consultas padrão. Essas agendas geralmente são organizadas em linhas de horários, durante os quais um serviço ou recurso está disponível.

Um slot é uma unidade em um schedule. Um slot representa a menor unidade de tempo ou quantidade em que um serviço ou recurso pode ser reservado. Dependendo da natureza do serviço ou recurso, pode haver mais de um slot definido em um dado instante. Por exemplo, se um serviço é uma sessão aberta de terapia em grupo com doze lugares disponíveis, então há doze slots para aquele bloco de tempo.

**Ator — a que o schedule se aplica**

O schedule pertence a uma única instância de um serviço ou recurso. Normalmente é um HealthcareService, Practitioner, Location ou Device. No caso em que um único recurso pode prestar serviços diferentes, potencialmente em locais diferentes, o recurso agendável é considerado a composição dos atores. Por exemplo, se um profissional pode prestar serviços em vários locais, ele pode ter um schedule por local, em que cada schedule inclui tanto o ator profissional quanto o ator local. Ao reservar um agendamento com vários recursos agendáveis, pode ser preciso verificar vários schedules, dependendo da configuração do sistema.

Se um agendamento tiver dois profissionais, um dispositivo médico específico e uma sala, pode haver um schedule para cada um desses recursos, que talvez precise ser consultado para garantir que não ocorram conflitos. Se o schedule precisasse ser consultado, então haveria um criado cobrindo o horizonte de planejamento para o horário do agendamento.

**Verificar disponibilidade — busca**

Ao verificar a disponibilidade para um agendamento, quem cria o agendamento deve determinar quais schedules são aplicáveis e, então, procurar slots disponíveis em cada schedule.

Determinar quais schedules devem ser consultados muitas vezes envolve buscar pelas propriedades dos atores referenciados, como o ServiceCategory do HealthcareService ou o Address de uma Location.

O parâmetro type pode ser usado para filtrar o tipo de serviço que pode ser reservado nos slots associados.

Se todos os slots estiverem ocupados, quem chama pode tentar reservar um agendamento em um slot já reservado, mas as regras de negócio do servidor ditarão se o overbooking (reserva acima da capacidade) é permitido, ou se o agendamento pode receber prioridade maior e ficar com o slot em overbooking.

Este recurso é referenciado por [TriggerDefinition](https://hl7.org/fhir/R4/metadatatypes.html#TriggerDefinition) e [Slot](https://hl7.org/fhir/R4/slot.html#Slot).

#### Slot

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/slot.html)

Recursos Slot são usados para fornecer horários (time-slots) que podem ser reservados por meio de um appointment. Eles não fornecem nenhuma informação sobre agendamentos disponíveis, apenas o horário e, opcionalmente, para que o horário pode ser usado. São, na prática, espaços de tempo livre/ocupado. Slots também podem ser marcados como ocupados sem ter agendamentos associados.

Um slot pode ter mais de um agendamento alocado a ele. Um sistema de agendamento pode permitir várias alocações até um número específico de vagas. Um exemplo desse tipo de uso é quando o slot é usado para um serviço em grupo que permite 5 participantes ao mesmo tempo.

Um slot pode ser marcado como over-booked (com reservas acima da capacidade), indicando que há agendamentos demais alocados a ele.

Em algumas situações, um serviço pode ter um conjunto específico de slots reservados para usos específicos, como "walk-ins" (atendimento sem hora marcada), ou uma organização específica pode ter uma "reserva fixa" para as manhãs de quinta-feira. Isso deve ser representado usando o campo appointmentType com um valor especificado e acordado. Permissões de segurança ou regras de negócio específicas do sistema podem garantir que apenas agendamentos elegíveis sejam alocados a eles.

Se um serviço tivesse uma agenda semanal criada que permitisse oito agendamentos de 1 hora em cada dia útil da semana (segunda a sexta), isso seria construído com um único recurso Schedule, com as datas de início e fim da semana definidas, e 40 (5x8) recursos Slot associados a ele. À medida que os agendamentos preenchem a agenda, esses slots seriam marcados individualmente como ocupados conforme os agendamentos fossem alocados neles. Os slots de um schedule não precisam ter o mesmo tamanho e podem ser diferentes em dias diferentes da semana.

Instâncias de Slot não incluem nenhuma informação de recorrência. Se forem desejadas informações de recorrência, elas serão gerenciadas fora desses recursos ou incluídas como extensões.

Observe que reservar um agendamento não exige necessariamente que recursos Slot sejam identificados. Ao tentar reservar um agendamento, se o solicitante souber de antemão quais recursos agendáveis são necessários, é apropriado identificar slots individuais nos schedules desses recursos antes de criar o agendamento. No entanto, em alguns cenários de agendamento médico, determinar quais recursos são necessários para um agendamento é muito complexo, e outras opções que não o uso de schedule+slot podem ser uma solução melhor.

Este recurso é referenciado por [Appointment](https://hl7.org/fhir/R4/appointment.html#Appointment).

#### VerificationResult

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/verificationresult.html)

O VerificationResult pode ser usado quando um conteúdo (como o encontrado em um diretório) é agregado entre sistemas e os detalhes desse processo precisam ser registrados, para poder determinar a provável exatidão do conteúdo.

### Management (Gestão)

#### Encounter

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/encounter.html)

Um encontro (encounter) do paciente é caracterizado também pelo ambiente em que ocorre. Entre eles estão encontros ambulatoriais, de emergência, de atenção domiciliar, de internação e virtuais. Um Encounter abrange o ciclo de vida desde a pré-admissão, o encontro propriamente dito (para encontros ambulatoriais) e a admissão, permanência e alta (para encontros de internação). Durante o encontro, o paciente pode passar de profissional para profissional e de local para local.

Por causa do escopo amplo do Encounter, nem todos os elementos serão relevantes em todos os ambientes. Por isso, as informações relacionadas a admissão/alta são mantidas em um componente separado, Hospitalization, dentro do Encounter. O elemento *class* é usado para distinguir entre esses ambientes, o que orientará validações adicionais e a aplicação de regras de negócio.

Também há uma variação considerável de organização para organização (e entre jurisdições e países) sobre quais eventos de negócio correspondem ao início de um novo Encounter, ou sobre qual nível de agregação é usado para o Encounter. Por exemplo, cada visita de um profissional durante uma internação pode gerar uma nova instância de Encounter, mas, dependendo da prática local e dos sistemas envolvidos, pode muito bem ser que isso seja agregado em uma única instância para toda a internação. Pode haver agregação ainda maior quando jurisdições introduzem grupos de Encounters por motivos financeiros ou outros. Encounters podem ser agregados ou agrupados sob outros Encounters usando o elemento *partOf*. Veja exemplos abaixo (na página original).

Instâncias de Encounter podem existir antes de o encontro de fato acontecer, para transmitir informações de pré-admissão, inclusive usando elementos do Encounter para refletir a data de início planejada ou os locais planejados do encontro. Nesse caso, o elemento *status* é definido como 'planned'.

O componente Hospitalization se destina a armazenar as informações estendidas relativas a um evento de internação. Espera-se sempre que ele tenha o mesmo período do próprio encontro. Quando o período for diferente, deve ser usada outra instância de encounter para registrar essas informações, como partOf (parte de) esta instância de encounter.

Procedure e Encounter têm referências um ao outro, e elas devem apontar para procedimentos diferentes: uma para o procedimento realizado durante o encontro (armazenada em Procedure.encounter) e outra para os casos em que um encontro é resultado de outro procedimento (armazenada em Encounter.indication), como um encontro de acompanhamento para resolver complicações de um procedimento anterior.

**Gestão de status**

Durante o ciclo de vida de um encontro, ele passará por muitos status. Normalmente, eles seguem a ordem do fluxo de trabalho da organização: planned, in-progress, finished/cancelled. Essas informações de status muitas vezes são usadas para outras coisas, e muitas vezes é necessária uma análise do histórico de status. Isso poderia ser feito percorrendo todas as versões do encounter, verificando o período de cada uma e, então, fazendo algum tipo de pós-processamento. Para diminuir esse trabalho (ou quando um sistema não dá suporte a históricos de recursos), é incluído um componente de histórico de status.

Não há indicação direta, apenas pelo campo status, de se um encontro é considerado "admitido" (internado). O contexto do encontro e as práticas/políticas/fluxos/tipos de negócio podem influenciar essa definição (por exemplo, unidade de cuidados agudos, centro de cuidados a idosos, clínica ambulatorial, departamento de emergência, clínica comunitária). Os status "arrived", "triaged" ou "in progress" poderiam ser considerados o início da admissão, e também ter o subcomponente hospitalization preenchido.

O status "on leave" (de licença) pode ou não fazer parte da admissão, por exemplo se o paciente recebeu permissão para ir para casa no fim de semana ou para algum outro tipo de evento externo. A localização também provavelmente será preenchida com um status de localização "present". Em outros exemplos, como uma visita ambulatorial (procedimento de um dia — colonoscopia), o paciente também poderia ser considerado admitido; portanto, o encounter não tem uma definição fixa de admitido. No mínimo, acreditamos que um paciente ESTÁ admitido quando o status é in-progress.

#### EpisodeOfCare

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/episodeofcare.html)

O recurso EpisodeOfCare contém informações sobre a associação de um Patient com um prestador de serviços de saúde durante um período de tempo, no qual podem ocorrer atividades de saúde relacionadas.

Em muitos casos, isso representa um período em que o prestador tem algum nível de responsabilidade pelo cuidado do paciente em relação a uma condição ou problema específico, mesmo que não esteja participando de um encontro no momento.

Esses recursos normalmente são conhecidos, nos sistemas existentes, como:

- EpisodeOfCare: caso, programa, problema, episódio
- Encounter: visita, contato

**Várias organizações e transferência de cuidado**

Muitas organizações podem estar envolvidas em um EpisodeOfCare; no entanto, cada organização terá sua própria instância do recurso EpisodeOfCare, que acompanha a sua responsabilidade com o paciente.

Quando uma Organization conclui seu envolvimento com o paciente, ela transfere o cuidado para outra Organization. Isso muitas vezes acontece na forma de um encaminhamento para outra Organization (ou Organizations).

Quando um encaminhamento é recebido, um novo EpisodeOfCare pode ser criado para essa organização. O(s) passo(s) inicial(is) do fluxo de admissão do encaminhamento muitas vezes envolvem algum tipo de avaliação, elegibilidade, capacidade, níveis de cuidado, o que pode levar algum tempo. Depois que o processo de admissão é concluído e o paciente é aceito, muitas vezes é criado um CarePlan.

> Nota da tradução: a primeira frase do parágrafo "Quando uma Organization conclui..." está incompleta no original ("When an Organization completes their involvement with the patient and transfers care to another Organization."); a tradução a completa com o sentido evidente.

#### Flag

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/flag.html)

Um flag é um aviso ou notificação de algum tipo apresentado ao usuário — que pode ser um clínico ou alguma outra pessoa envolvida no cuidado do paciente. Normalmente representa algo de importância suficiente para justificar algum tipo de exibição especial, e não apenas uma nota no recurso. Um flag tem um subject (sujeito), que representa o recurso que vai disparar a sua exibição. Esse subject pode ser de tipos diferentes, como descrito nos exemplos abaixo:

- uma nota de que o paciente tem uma conta em atraso, que o prestador talvez queira conversar com ele — em caso de dificuldades financeiras, por exemplo (subject = Patient)
- um surto de Ebola em uma determinada região (subject = Location), de modo que todos os pacientes dessa região têm um risco maior de ter essa condição
- um determinado prestador está indisponível para encaminhamentos durante um certo período (subject = Practitioner)
- um paciente que está inscrito em um ensaio clínico (subject = Group)
- orientações ou ressalvas especiais a observar ao seguir um protocolo (subject = PlanDefinition)
- avisos de que o uso de um medicamento de um formulário exige aprovação especial (subject = Medication)
- etc.

Um flag normalmente é apresentado como um rótulo em um lugar de destaque no registro, para avisar o clínico sobre possíveis problemas, embora também possa aparecer em outros contextos; por exemplo, notas aplicáveis a um técnico de radiologia, ou a um clínico que faz uma visita domiciliar. Para pacientes, as informações do flag muitas vezes são derivadas do registro e, portanto, para um clínico meticuloso e cuidadoso, que tem tempo de revisar as notas, serão redundantes. No entanto, dado o volume de informações frequentemente encontrado nos registros dos pacientes e as consequências potencialmente graves de perder de vista alguns fatos, essa redundância é considerada apropriada. Além disso, alguns flags podem refletir informações não registradas em nenhum outro recurso do registro (por exemplo, "o paciente tem um cachorro grande em casa").

Em linha com o seu propósito, um flag é conciso, destacando um pequeno conjunto de questões de alta prioridade em meio ao conjunto muito maior de dados do prontuário. Leitores que queiram mais detalhes devem consultar o prontuário ou outra fonte de informação. Deve-se ter cautela ao criar instâncias de Flag. Se forem criadas entradas para informações que poderiam ser obtidas em tempo suficientemente hábil revisando o registro do paciente, a própria lista de flags se tornará excessiva e deixará de cumprir o propósito pretendido.

Espera-se que os flags permaneçam em um registro por algum período de tempo e que sejam, no máximo, direcionados a tipos específicos de profissionais ou a profissionais de um sistema específico.

Exemplos de questões relacionadas ao paciente que podem aparecer em flags:

- riscos para o paciente (risco funcional de quedas, medida protetiva contra o cônjuge, alergia ao látex)
- necessidades do paciente de acomodações especiais (deficiência auditiva, necessidade de tampas fáceis de abrir)
- riscos para os prestadores (cachorro em casa, o paciente pode morder, precauções de controle de infecção)
- questões administrativas (informações incompletas, pré-pagamento exigido por risco de crédito)

Exemplos de questões que não devem aparecer **apenas** em flags:

- possível alergia ou interação medicamentosa com uma terapia planejada (use [DetectedIssue](https://hl7.org/fhir/R4/detectedissue.html))
- reação adversa conhecida a uma substância (use [AllergyIntolerance](https://hl7.org/fhir/R4/allergyintolerance.html))

Observe que incluímos "alergia ao látex" na lista "dentro do escopo" e "alergia" na lista "fora do escopo". O recurso Flag não foi projetado para substituir o processo normal de verificação de pedidos, e não se deve esperar ver todas as alergias em Flags. No entanto, se houver uma atividade que possa ocorrer antes de uma avaliação cuidadosa do registro (por exemplo, calçar luvas de látex) e essa atividade puder representar um risco para o paciente, esse é o tipo de situação que o Flag se destina a apoiar.

As diretrizes específicas sobre que tipo de informação é apropriado expor usando Flag, bem como sobre quais categorias de indivíduos devem ver determinados flags, variam conforme a comunidade de interoperabilidade.

#### List

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/list.html)

O recurso List é uma coleção plana, possivelmente ordenada, de registros. Recursos List são usados em muitos lugares, incluindo alergias, medicamentos, alertas, histórico familiar, histórico médico etc. Recursos List podem ser usados para apoiar listas clínicas específicas de um paciente, bem como listas que gerenciam fluxos de trabalho, como o acompanhamento de pacientes, a gestão de casos de ensino etc. Os recursos suportados pelo recurso List podem ser homogêneos — formados por um único tipo de recurso (por exemplo, listas de alergias) — ou heterogêneos — contendo uma variedade de recursos (por exemplo, uma lista de problemas que inclui [Conditions](https://hl7.org/fhir/R4/condition.html), [AllergyIntolerances](https://hl7.org/fhir/R4/allergyintolerance.html), [Procedures](https://hl7.org/fhir/R4/procedure.html) recentes etc.).

As listas normalmente incluem referências aos recursos que compõem a lista; no entanto, em alguns casos, os detalhes do conteúdo da lista podem ser expressos apenas em narrativa; por exemplo, um registro em texto de um histórico familiar. O recurso List só é necessário se houver a necessidade de filtrar o conjunto de recursos por um mecanismo que não possa ser realizado por uma consulta simples; por exemplo, não há necessidade de ter uma lista de todos os [AllergyIntolerances](https://hl7.org/fhir/R4/allergyintolerance.html) que existem em um servidor para um determinado paciente. No entanto, List é um mecanismo apropriado para fornecer uma lista filtrada do subconjunto de AllergyIntolerances considerados "atuais". Listas podem conter outras listas, criando uma coleção aninhada de listas.

Consultar uma List de recursos como AllergyIntolerance, Condition ou recursos relacionados a medicamentos é diferente de consultar o endpoint específico do recurso. Por exemplo, uma List de recursos AllergyIntolerance representaria um retrato (snapshot) curado, em um determinado momento, das alergias e intolerâncias do paciente. Por outro lado, consultar o endpoint de AllergyIntolerance normalmente produziria um conjunto maior de registros, pois seria ao mesmo tempo não curado (podendo conter registros duplicados ou desatualizados) e atual — gerado com base nas informações de "agora", e não da última vez que uma pessoa revisou manualmente a instância do recurso List. Qual mecanismo é mais apropriado para recuperar dados varia conforme o caso de uso. Em alguns casos, os sistemas podem não ter uma List curada adequada para consultar.

Observe que a presença de um item em um recurso List NÃO DEVE (SHALL NOT) mudar o significado de nenhuma informação que seria entendida ao olhar o item fora do contexto da List, porque os itens podem ser acessados diretamente fora da List por meios RESTful ou depois que um documento é processado. Por exemplo, uma List com um código que significa "condições refutadas" não pode ter itens que sejam recursos [Condition](https://hl7.org/fhir/R4/condition.html) que não tenham `verificationStatus` igual a [refuted](https://hl7.org/fhir/R4/valueset-condition-clinical.html#refuted).

#### Library

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/library.html)

O recurso Library é um contêiner de uso geral para ativos de conhecimento clínico. Esses ativos podem ser definidos usando uma representação não FHIR, como uma biblioteca compartilhável de lógica clínica escrita em Clinical Quality Language (CQL), ou o XML Schema de um modelo de informação, ou podem ser definidos usando recursos FHIR, como a descrição de um protocolo representado por um recurso PlanDefinition. Além de representar os metadados da biblioteca, o recurso tem elementos para acompanhar dependências, bem como para representar os parâmetros e os requisitos de dados de qualquer funcionalidade de expressões fornecida pela biblioteca.

Para ativos não FHIR, o conteúdo real da biblioteca é representado usando o tipo de dado Attachment e pode ser referenciado por uma URL ou incorporado como uma string codificada em base-64. De qualquer forma, o elemento `contentType` do attachment é usado para indicar a representação do conteúdo da biblioteca.

Observe que, como o conteúdo da biblioteca pode estar incorporado e também ser recuperável de um repositório externo pela URL do attachment, existe a possibilidade de o conteúdo incorporado ser diferente do conteúdo no repositório. Com versionamento e governança adequados, isso nunca deveria ocorrer, mas, para minimizar o impacto potencial dessa possibilidade, os implementadores DEVEM (SHALL) dar precedência ao conteúdo incorporado de uma biblioteca quando ele estiver presente.

---

## Clinical (Clínico)

### Summary (Resumo)

#### AllergyIntolerance

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/allergyintolerance.html)

Um registro da avaliação clínica de uma alergia ou intolerância; uma propensão, ou um risco potencial para um indivíduo, de ter uma reação adversa em uma exposição futura à substância especificada, ou a uma classe de substâncias.

Quando uma propensão é identificada, serve para registrar informações ou evidências sobre um evento de reação caracterizado por qualquer resposta fisiológica prejudicial ou indesejável que seja específica do indivíduo e desencadeada pela exposição do indivíduo à substância ou classe de substâncias identificada.

As substâncias incluem, mas não se limitam a: uma substância terapêutica administrada corretamente, na dose adequada para o indivíduo; alimentos; material derivado de plantas ou animais; ou veneno de picadas de insetos.

**Nota para revisores**

Questões atualmente em aberto para este recurso:

- Este recurso representa uma condição de suscetibilidade a uma substância, com uma lista de eventos e/ou sintomas de apoio, e não tem relação direta com um arcabouço de notificação de eventos; isso será reavaliado quando recursos e/ou perfis de notificação de eventos adversos forem adicionados ao FHIR.
- Outros modelos HL7 e o arquétipo openEHR têm "data de exposição", mas isso não foi encontrado em nenhum dos sistemas pesquisados, por isso foi deixado como extensão (mais apropriado para a notificação de eventos adversos).

#### AdverseEvent

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/adverseevent.html)

AdverseEvent é um recurso de evento do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

Este recurso se aplica a eventos que ocorrem durante o cuidado médico ou a pesquisa médica e que podem afetar um indivíduo como receptor de cuidados ou participante de um estudo de pesquisa. Há também eventos que ocorrem em um ambiente de cuidado e que podem ou não afetar um indivíduo, mas que tinham o potencial de causar um evento adverso. As organizações de saúde monitoram e notificam tanto os eventos adversos quanto os eventos que tinham o potencial de causar dano ao paciente. Os dados muitas vezes são agregados para fins de notificação.

Um evento adverso é o resultado de uma intervenção que causou dano não intencional a um sujeito específico ou a um grupo de sujeitos. Exemplos de eventos adversos incluem a administração de um medicamento errado ou de uma dose errada de um medicamento, causando uma reação adversa; o uso de um dispositivo implantado que causa uma infecção; ou um biológico usado durante um estudo de pesquisa que causa insuficiência renal inesperada. Esses eventos se caracterizam pela necessidade de registrar causa e efeito (embora possam não ser conhecidos no momento do evento), gravidade e desfecho.

O contexto de um evento adverso também é importante. Um sujeito pode ter condição(ões) ou tratamentos em curso (medicamentos, dieta, dispositivos) que afetam a sua resposta a um medicamento, dispositivo ou procedimento recém-introduzido. Conhecer essas variáveis é essencial para estabelecer uma relação de causa e efeito para um evento adverso.

Um evento adverso potencial também pode ser chamado de quase erro (near miss) ou de erro. Também são eventos, mas, por terem sido detectados, não causaram dano a um sujeito. Exemplos de eventos adversos potenciais incluem um problema de produto, como um marca-passo defeituoso detectado antes da implantação; um médico trabalhando simultaneamente em dois prontuários eletrônicos que percebe que o pedido de um medicamento foi registrado no paciente errado e então cancela o pedido; ou um paciente com alergia a amendoim que percebe que a bandeja do jantar do hospital contém amendoim e não come o amendoim.

#### Condition

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/condition.html)

Condition é um dos recursos de [evento (event)](https://hl7.org/fhir/R4/workflow.html#event) da especificação de [workflow](https://hl7.org/fhir/R4/workflow.html) do FHIR.

Este recurso é usado para registrar informações detalhadas sobre uma condição, problema, diagnóstico ou outro evento, situação, questão ou conceito clínico que tenha chegado a um nível de preocupação. A condição pode ser um diagnóstico pontual no contexto de um encontro, pode ser um item da lista de problemas do profissional ou pode ser uma preocupação que não consta da lista de problemas do profissional. Muitas vezes, uma condição diz respeito à avaliação e à afirmação, por um clínico, de um aspecto específico do estado de saúde do paciente. Ela pode ser usada para registrar informações sobre uma doença/enfermidade identificada pela aplicação do raciocínio clínico sobre os achados patológicos e fisiopatológicos (diagnóstico); ou a identificação de questões/situações de saúde que o profissional considera prejudiciais ou potencialmente prejudiciais e que podem ser investigadas e manejadas (problema); ou outra questão/situação de saúde que possa exigir monitoramento e/ou manejo contínuos (questão/preocupação de saúde).

O recurso Condition pode ser usado para registrar um certo estado de saúde do paciente que normalmente não representa um desfecho negativo, por exemplo, gravidez. O recurso Condition pode ser usado para registrar uma condição posterior a um procedimento, como a condição "amputado abaixo do joelho" (Amputee-BKA) após um procedimento de amputação.

Embora as condições muitas vezes resultem da avaliação e da afirmação, por um clínico, de um aspecto específico do estado de saúde do paciente, elas também podem ser expressas pelo paciente, por uma pessoa relacionada ou por qualquer membro da equipe de cuidado. Um clínico pode ter uma preocupação com uma condição do paciente (por exemplo, anorexia) que não preocupa o paciente. Da mesma forma, o paciente pode ter uma condição (por exemplo, queda de cabelo) que não chega a um nível de importância que justifique estar na lista de problemas do profissional.

Por exemplo, cada uma das condições a seguir poderia chegar a um nível de importância que justifique estar em uma lista de problemas ou preocupações, por causa do seu impacto direto ou indireto na saúde do paciente. Esses exemplos também podem ser representados usando outros recursos, como [FamilyMemberHistory](https://hl7.org/fhir/R4/familymemberhistory.html), [Observation](https://hl7.org/fhir/R4/observation.html) ou [Procedure](https://hl7.org/fhir/R4/procedure.html).

- desempregado
- sem transporte (ou outras barreiras)
- suscetibilidade a quedas
- exposição a doença transmissível
- histórico familiar de doença cardiovascular
- medo de câncer
- marca-passo cardíaco
- amputado abaixo do joelho (Amputee-BKA)
- risco de vírus Zika após viagem a um país
- ex-fumante
- viagem planejada a um país (que exige imunizações)
- acidente com veículo automotor
- paciente fez cirurgia de revascularização do miocárdio (ponte de safena)

#### Procedure

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/procedure.html)

Procedure é um dos recursos de [evento (event)](https://hl7.org/fhir/R4/workflow.html#event) da especificação de [workflow](https://hl7.org/fhir/R4/workflow.html) do FHIR.

Este recurso é usado para registrar os detalhes de procedimentos atuais e históricos realizados em um paciente ou para ele. Um procedimento é uma atividade realizada em um paciente, com ele ou para ele, como parte da prestação de cuidados. Exemplos incluem procedimentos cirúrgicos, procedimentos diagnósticos, procedimentos endoscópicos, biópsias, aconselhamento, fisioterapia, serviços de apoio pessoal, serviços de cuidado diurno para adultos, transporte não emergencial, adaptação da residência, exercícios etc. Os procedimentos podem ser realizados por um profissional de saúde, por um prestador de serviços, por um amigo ou parente ou, em alguns casos, pelo próprio paciente.

Este recurso fornece informações resumidas sobre a ocorrência do procedimento e não se destina a fornecer retratos em tempo real de um procedimento enquanto ele acontece, embora, para procedimentos de longa duração, como a psicoterapia, ele possa representar informações em nível de resumo sobre o progresso geral. A criação de um recurso para apoiar informações detalhadas de procedimentos em tempo real aguarda a identificação de um caso de uso de implementação específico para compartilhar essas informações.

#### FamilyMemberHistory

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/familymemberhistory.html)

FamilyMemberHistory é um dos recursos de [evento (event)](https://hl7.org/fhir/R4/workflow.html#event) da especificação de [workflow](https://hl7.org/fhir/R4/workflow.html) do FHIR.

Este recurso registra condições de saúde significativas de um determinado indivíduo aparentado com o sujeito. Essas informações podem ser conhecidas com níveis diferentes de precisão. Às vezes a condição exata é conhecida ("asma") e às vezes é menos precisa ("algum tipo de câncer"). Da mesma forma, às vezes a pessoa pode ser identificada ("minha tia Agatha") e às vezes tudo o que se sabe é que a pessoa era um tio.

Este recurso representa uma estrutura simples usada para registrar um histórico familiar "elementar" de um determinado membro da família. No entanto, ele também pode ser a base para registrar um histórico mais rigoroso, útil para análises genéticas e outras — veja o perfil [Genetic Pedigree](https://hl7.org/fhir/R4/familymemberhistory-genetic.html) como exemplo.

O histórico familiar completo de um indivíduo pode ser representado combinando referências a instâncias de **FamilyMemberHistory** em uma instância do recurso [List](https://hl7.org/fhir/R4/list.html).

Este recurso é referenciado por [AdverseEvent](https://hl7.org/fhir/R4/adverseevent.html#AdverseEvent) e [ClinicalImpression](https://hl7.org/fhir/R4/clinicalimpression.html#ClinicalImpression).

#### ClinicalImpression

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/clinicalimpression.html)

Fazer uma avaliação clínica é uma parte fundamental do fluxo de trabalho de um clínico, realizada repetidamente ao longo do dia. Apesar disso — ou talvez por causa disso — há uma grande variação na forma como as impressões clínicas são registradas. Algumas avaliações clínicas resultam simplesmente em uma impressão registrada como uma única nota de texto no "registro" do paciente (por exemplo, "Evolução satisfatória, continuar o tratamento"), enquanto outras estão associadas a um registro cuidadoso e detalhado das evidências reunidas e do raciocínio que levou a um diagnóstico diferencial, e há um contínuo entre esses extremos. Este recurso se destina a cobrir todos esses casos de uso.

A avaliação está intimamente ligada ao processo de cuidado. Ela pode ocorrer no contexto de um plano de cuidado e muitas vezes resulta em um plano de cuidado novo (ou revisado). Normalmente, as avaliações clínicas fazem parte de um processo contínuo de cuidado, e o paciente será reavaliado repetidamente. Por isso, a impressão clínica pode referenciar explicitamente os planos de cuidado (o anterior e o resultante) e referenciar uma impressão anterior à qual esta impressão dá sequência.

Uma impressão é uma síntese clínica das informações e/ou uma opinião formada, que é o resultado do processo de avaliação clínica. O ClinicalImpression pode levar à declaração de uma Condition sobre um paciente.

No FHIR, um assessment (avaliação) normalmente é um instrumento ou ferramenta usada para coletar informações sobre um paciente.

**Nota de uso experimental (Trial-Use):** ao contrário de muitos outros recursos, há pouca experiência anterior com a troca de registros de avaliações clínicas. Por isso, este recurso deve ser considerado especialmente sujeito a revisões contínuas. Em termos de escopo e uso, o grupo de trabalho Patient Care quer chamar a atenção de revisores e implementadores para as seguintes questões:

- Quando uma impressão clínica existente é revisada, em vez de criar uma nova (que referencia a existente)? Como isso afeta o status? Qual é a relação entre o status do diagnóstico e o status da impressão? (Por exemplo, em uma impressão "provisória", qual parte é provisória?)
- Esta estrutura não diferencia entre um diagnóstico de trabalho e um diagnóstico final. Dada uma resposta à pergunta anterior, deveria diferenciar?
- É preciso esclarecer melhor a relação entre plano de cuidado e impressão. Tanto as respostas às perguntas anteriores quanto as discussões em andamento sobre revisões do plano de cuidado influenciarão o desenho da impressão clínica.
- O prognóstico deve ser representado e, se sim, com quanta estrutura?
- Uma impressão deve referenciar outras impressões relacionadas? (Relacionadas como?)
- Investigações — a especificação precisa de um bom value set para o código do grupo e vai continuar avaliando o nome "investigations".

Comentários são bem-vindos [aqui](http://hl7.org/fhir-issues).

#### DetectedIssue

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/detectedissue.html)

**Este recurso é um recurso de *evento* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Event](https://hl7.org/fhir/R4/workflow.html#event).

Este recurso se aplica a várias circunstâncias em que há uma preocupação com um conjunto de atividades clínicas existente ou proposto. A questão pode se referir a uma única ação, a uma ação proposta ou a várias ações. Ele não se aplica a questões técnicas (por exemplo, falta de permissões do usuário), mas pode se referir à violação de limitações do consentimento do paciente. Exemplos incluem:

- interações medicamentosas (drug-drug interactions)
- terapia inadequada (dose, frequência ou local do corpo errados)
- terapia duplicada

Este recurso representa uma instância específica de um problema potencial para um determinado paciente. Ele **não** se destina a representar conhecimento geral, independente do paciente. Este recurso também **não** se destina a ser usado na definição de proibições gerais de ações, como "Sem AINEs", "Sem formas farmacêuticas orais sólidas" ou "Sem ressonâncias — tatuagens metálicas". Essas orientações podem ser registradas usando os recursos [AllergyIntolerance](https://hl7.org/fhir/R4/allergyintolerance.html) e/ou [Flag](https://hl7.org/fhir/R4/flag.html). Da mesma forma, este recurso não deve ser usado para registrar fatos clínicos que possam implicar contraindicações, como gravidez, amamentação, preferências do paciente, procedimentos anteriores etc. Esses seriam representados usando [Condition](https://hl7.org/fhir/R4/condition.html), [Procedure](https://hl7.org/fhir/R4/procedure.html) ou outros recursos.

### Diagnostics (Diagnóstico)

#### Observation

**Maturidade:** N (normativo) · [Página R4](https://hl7.org/fhir/R4/observation.html)

Este recurso é um [*recurso de evento*](https://hl7.org/fhir/R4/workflow.html#event) do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html).

As observações são um elemento central na saúde, usadas para apoiar o diagnóstico, monitorar a evolução, determinar linhas de base e padrões e até registrar características demográficas. A maioria das observações são asserções simples do tipo nome/valor, com alguns metadados, mas algumas observações agrupam logicamente outras observações, ou são até observações com vários componentes. Observe que o recurso [DiagnosticReport](https://hl7.org/fhir/R4/diagnosticreport.html) fornece um contexto clínico ou de fluxo de trabalho para um conjunto de observações, e o recurso Observation é referenciado pelo DiagnosticReport para representar dados laboratoriais, de imagem e outros dados clínicos e diagnósticos, formando um laudo completo.

Usos do recurso Observation incluem:

- sinais vitais, como [peso corporal](https://hl7.org/fhir/R4/observation-example.html), [pressão arterial](https://hl7.org/fhir/R4/observation-example-bloodpressure.html) e [temperatura](https://hl7.org/fhir/R4/observation-example-f202-temperature.html)
- dados laboratoriais, como [glicemia](https://hl7.org/fhir/R4/observation-example-f001-glucose.html) ou uma [TFG estimada](https://hl7.org/fhir/R4/observation-example-f205-egfr.html)
- resultados de imagem, como [densidade óssea](https://hl7.org/fhir/R4/observation-example-bmd.html) ou medidas fetais
- achados clínicos\*, como [dor à palpação abdominal](https://hl7.org/fhir/R4/observation-example-abdo-tender.html)
- medições de dispositivos, como [dados de ECG](https://hl7.org/fhir/R4/observation-example-sample-data.html) ou [dados de oximetria de pulso](https://hl7.org/fhir/R4/observation-example-satO2.html)
- instrumentos de avaliação clínica, como [APGAR](https://hl7.org/fhir/R4/observation-example-5minute-apgar-score.html) ou a [escala de coma de Glasgow](https://hl7.org/fhir/R4/observation-example-glasgow.html)
- características pessoais, como [cor dos olhos](https://hl7.org/fhir/R4/observation-example-eye-color.html)
- história social, como uso de tabaco, apoio familiar ou estado cognitivo
- características fundamentais, como status de gravidez ou uma declaração de óbito

\*Os limites entre achados clínicos e distúrbios continuam sendo um desafio na ontologia médica. Consulte a seção Boundaries abaixo (na página original) e a de [Condition](https://hl7.org/fhir/R4/condition.html#bnr) para orientações gerais. Esses limites podem ser esclarecidos perfilando o Observation para um caso de uso específico.

**Perfis principais (core) de Observation — [Trial Use](https://hl7.org/fhir/R4/versions.html#std-process)**

Os seguintes [perfis](https://hl7.org/fhir/R4/profiling.html) principais do recurso Observation também foram definidos. Se as implementações usarem este recurso ao expressar como dados estruturados os conceitos específicos do perfil, elas **DEVEM (SHALL)** estar em conformidade com os seguintes perfis:

| Perfil | Descrição |
|---|---|
| [Vital signs](https://hl7.org/fhir/R4/observation-vitalsigns.html) | O perfil FHIR Vital Signs define as expectativas mínimas para o recurso Observation registrar, buscar e recuperar os sinais vitais (por exemplo, temperatura, pressão arterial, frequência respiratória etc.) associados a um paciente |

#### Media

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/media.html)

**Nota de uso experimental (Trial-Use):** os grupos de trabalho Orders and Observations querem chamar a atenção de quem vota (balloter) para o fato de que observações que exigem os tipos de dados de anexo são representadas pelo recurso Media em vez de Observation. Houve várias mudanças significativas no recurso Media para alinhá-lo com [Observation](https://hl7.org/fhir/R4/observation.html) e com o padrão de [evento](https://hl7.org/fhir/R4/event.html) do workflow, incluindo:

1. A adição dos elementos [partOf](https://hl7.org/fhir/R4/media-definitions.html#Media.partOf) e [issued](https://hl7.org/fhir/R4/media-definitions.html#issued).
2. O `type` obrigatório foi alterado para um [category](https://hl7.org/fhir/R4/media-definitions.html#category) opcional, e o elemento `subtype` foi renomeado para [modality](https://hl7.org/fhir/R4/media-definitions.html#modality).
3. Foram adicionados alvos de referência aos elementos `subject`, `operator` e `basedOn`.
4. A adição de várias [extensões de evento](https://hl7.org/fhir/R4/media-profiles.html#extensions) padrão.

O recurso Media contém fotos, vídeos e gravações de áudio. Ele é usado com mídias adquiridas ou usadas como parte do processo de cuidado à saúde. Alguns usos típicos:

- fotos e vídeos de procedimentos de diagnóstico ou de prestação de cuidados, para fins de registro
- imagens contidas em laudos diagnósticos

#### DiagnosticReport

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/diagnosticreport.html)

**Este recurso é um recurso de *evento* do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html). O grupo de trabalho Orders and Observation pretende alinhar este recurso com o padrão de workflow dos [recursos de *evento*](https://hl7.org/fhir/R4/workflow.html#event).**

Um diagnostic report (laudo diagnóstico) é o conjunto de informações normalmente fornecido por um serviço de diagnóstico quando as investigações são concluídas. As informações incluem uma mistura de resultados atômicos, laudos em texto, imagens e códigos. A mistura varia conforme a natureza do procedimento diagnóstico e, às vezes, conforme a natureza dos resultados de uma investigação específica. No FHIR, o laudo pode ser transmitido de várias formas, incluindo um [documento](https://hl7.org/fhir/R4/documents.html), a [API RESTful](https://hl7.org/fhir/R4/http.html) ou o arcabouço de [mensageria](https://hl7.org/fhir/R4/messaging.html). Em cada uma delas estaria incluído o próprio recurso DiagnosticReport.

O recurso DiagnosticReport tem informações sobre o próprio laudo e sobre o sujeito e, no caso de exames laboratoriais, sobre a amostra (specimen) do laudo. Ele também pode se referir aos detalhes do pedido e aos detalhes das observações atômicas ou às instâncias de imagem. As conclusões do laudo podem ser expressas como um simples bloco de texto, como dados codificados estruturados ou como um laudo totalmente formatado anexado, como um PDF.

O recurso DiagnosticReport é adequado para os seguintes tipos de laudos diagnósticos:

- laboratório (bioquímica clínica, hematologia, microbiologia etc.)
- patologia / histopatologia / disciplinas relacionadas
- investigações de imagem (raio-x, TC, RM etc.)
- outros diagnósticos — cardiologia, gastroenterologia etc.

O recurso DiagnosticReport não se destina a apoiar a apresentação de resultados cumulativos (apresentação em tabela de resultados passados e atuais no recurso). O recurso DiagnosticReport ainda não oferece suporte completo a laudos estruturados detalhados de sequenciamento; isso está planejado para uma versão futura.

#### Specimen

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/specimen.html)

Qualquer amostra de material:

- retirada de uma entidade biológica, viva ou morta
- retirada de um objeto físico ou do ambiente

Algumas amostras são biológicas e podem conter um ou mais componentes, incluindo, mas não se limitando a, moléculas celulares, células, tecidos, órgãos, fluidos corporais, embriões e produtos excretados pelo corpo (fonte: [NCI Thesaurus](http://ncit.nci.nih.gov/), modificado).

O recurso specimen abrange substâncias usadas em testes diagnósticos e ambientais. O foco do recurso specimen é o processo de coleta, conservação e processamento da amostra, bem como a origem da amostra. Isso é diferente do uso de Substance, que só é usado quando esses outros aspectos não são relevantes.

#### BodyStructure

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/bodystructure.html)

O recurso BodyStructure contém detalhes sobre a localização anatômica de uma amostra ou parte do corpo, incluindo informações do paciente, identificadores, bem como descrições em texto e imagens. Ele permite adicionar qualificadores, como lateralidade e direcionalidade, à localização anatômica nos casos de uso em que a pré-coordenação de códigos não é possível. O recurso BodyStructure apoia o registro e o acompanhamento de uma localização ou estrutura anatômica em um paciente fora do contexto de outro recurso. Por exemplo, ele pode ser o alvo de um recurso [Procedure](https://hl7.org/fhir/R4/procedure.html) ou de um recurso [Observation](https://hl7.org/fhir/R4/observation.html).

#### ImagingStudy

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/imagingstudy.html)

ImagingStudy fornece informações sobre um estudo de imagem DICOM e sobre as séries e os objetos de imagem desse estudo. Ele também fornece informações sobre como recuperar essas informações (em formato DICOM nativo ou em um formato renderizado, como JPEG). ImagingStudy é usado para disponibilizar informações sobre todas as partes de um único estudo DICOM.

Este recurso fornece mapeamentos dos seus elementos para atributos DICOM. Os atributos DICOM são identificados por uma tag de 32 bits, apresentada em forma canônica como dois valores hexadecimais de quatro dígitos entre parênteses e separados por vírgula, por exemplo (0008,103E). O nome e a representação de valor (tipo de dado) de cada atributo podem ser encontrados no [DICOM Part 6 Data Dictionary](http://medical.nema.org/medical/dicom/current/output/html/part06.html). O uso dos atributos no contexto dos objetos de informação, incluindo a descrição detalhada do uso, pode ser encontrado no [DICOM Part 3 Information Object Definitions](http://medical.nema.org/medical/dicom/current/output/html/part03.html). Os atributos usados nos modelos de informação de consulta DICOM, como "Number of Instances in Study", podem ser encontrados no [DICOM Part 4 Annex C](http://medical.nema.org/medical/dicom/current/output/html/part04.html#chapter_C).

ImagingStudy dá acesso a informações DICOM significativas, mas só eliminará a necessidade de consulta DICOM (por exemplo, QIDO-RS) nos casos mais simples. As instâncias DICOM não são armazenadas no recurso ImagingStudy; é preciso usar um servidor DICOM WADO-RS ou outro mecanismo de armazenamento.

Um ImagingStudy DEVE (SHALL) referenciar um estudo DICOM e PODE (MAY) referenciar um subconjunto desse estudo. Mais de um ImagingStudy PODE (MAY) referenciar o mesmo estudo DICOM ou subconjuntos diferentes do mesmo estudo DICOM.

#### QuestionnaireResponse

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/questionnaireresponse.html)

**QuestionnaireResponse** fornece uma lista completa ou parcial de respostas a um conjunto de perguntas, preenchida ao responder a um questionário. As perguntas podem ser incluídas diretamente ou por referência a um recurso [Questionnaire](https://hl7.org/fhir/R4/questionnaire.html), que define as perguntas, bem como as restrições sobre as respostas permitidas. Em alguns casos, podem ser fornecidas tanto as regras formais para editar o questionário (por meio do link para o [Questionnaire](https://hl7.org/fhir/R4/questionnaire.html)) quanto informações locais suficientes para permitir a renderização do questionário.

Cada vez que um questionário é preenchido para um sujeito diferente ou em um momento diferente, é gerado um QuestionnaireResponse distinto, embora possa ser possível editar ou atualizar um conjunto de respostas registrado anteriormente.

As respostas a questionários atendem à necessidade de comunicar dados originados de formulários usados em exames de história clínica, questionários de pesquisa e, às vezes, registros completos de especialidades clínicas. Em muitos sistemas, esses dados são coletados usando telas e formulários definidos pelo usuário. As respostas a questionários registram detalhes da coleta de dados — exatamente quais perguntas foram feitas, em que ordem, quais respostas foram dadas etc. Cada uma dessas perguntas faz parte do Questionnaire e, como tal, o Questionnaire é um recurso identificável separadamente, enquanto as perguntas individuais não são.

Exemplos de questionários incluem:

- história médica pregressa (PMH)
- doenças na família
- história social
- questionários de pesquisa e fichas clínicas (Case report forms — CRFs)
- formulários de qualidade e avaliação
- formulário de admissão do paciente (por exemplo, na prancheta)
- formulário de pedido de reembolso ao seguro

Recursos **QuestionnaireResponse** podem ser validados em relação ao seu [Questionnaire](https://hl7.org/fhir/R4/questionnaire.html) correspondente, para verificar se os grupos e as perguntas obrigatórios foram respondidos e se as respostas obedecem às restrições de cardinalidade, tipo de dado etc.

#### MolecularSequence

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/molecularsequence.html)

O recurso MolecularSequence foi projetado para descrever uma sequência atômica que contém o resultado do teste de sequenciamento com alinhamento e várias variações. Sequências atômicas podem ser conectadas pelo elemento link e formarão um grafo de sequências. Por esse método, uma sequência pode ser reportada. A informação completa da sequência genética, da qual as variações genéticas específicas fazem parte, é reportada por referência ao repositório GA4GH. Assim, o recurso FHIR MolecularSequence evita grandes cargas de dados genômicos, de forma análoga à que o recurso FHIR ImagingStudy referencia imagens grandes mantidas em outros sistemas. Para casos de uso e detalhes de como este recurso interage com outros recursos ou perfis de genômica clínica, consulte o documento de orientação de implementação [aqui](https://hl7.org/fhir/R4/genomics.html).

**Padrões e recursos genéticos incluem:**

- bancos de dados de variantes: [dbSNP](http://www.ncbi.nlm.nih.gov/projects/SNP/snp_ref.cgi), [ClinVar](http://www.ncbi.nlm.nih.gov/clinvar/) e [COSMIC](http://cancer.sanger.ac.uk/cosmic/)
- sequências de referência: [RefSeq](http://www.ncbi.nlm.nih.gov/refseq/) e [ENSEMBL](http://www.ensembl.org/index.html)

Este recurso foi projetado para descrever variações de sequência com significado clínico, com informações como:

- nome da variação representada
- tipo da variação
- região gênica ocupada pela variação
- tecido de origem usado para determinar o genótipo da variação
- qualidade do resultado

É fortemente incentivado fornecer neste recurso todas as informações disponíveis sobre quaisquer variantes reportadas, porque os sistemas receptores (por exemplo, pesquisa exploratória, análise de desfechos e notificação em saúde pública) podem usar essas informações para normalizar variantes ao longo do tempo ou entre fontes. No entanto, esses dados não devem ser usados para corrigir/alterar dinamicamente as representações de variantes para uso clínico fora do laboratório, por insuficiência de informações.

Os implementadores devem estar cientes de que a equivalência semântica dos resultados de variantes genéticas não pode ser garantida, a menos que haja um padrão acordado entre os sistemas que enviam e os que recebem.

### Medications (Medicamentos)

#### MedicationRequest

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/medicationrequest.html)

Este recurso abrange todos os tipos de pedidos de medicamentos para um paciente. Isso inclui prescrições para pacientes internados, bem como prescrições na comunidade (sejam atendidas pelo prescritor ou por uma farmácia). Também inclui pedidos de medicamentos sem prescrição (por exemplo, aspirina), nutrição parenteral total e suplementos alimentares/vitamínicos. Pode ser usado para apoiar o pedido de dispositivos relacionados a medicamentos. Não se destina a ser usado para prescrever dietas específicas, nem para pedir itens não relacionados a medicamentos (óculos, suprimentos etc.). Além disso, o MedicationRequest pode ser usado para relatar pedidos/solicitações de sistemas externos que foram informados para fins de informação, que não têm caráter oficial e sobre os quais não se espera que haja ação (por exemplo, dispensação ou administração).

O recurso MedicationRequest é um recurso de "solicitação" (request) do ponto de vista do workflow do FHIR — veja [Workflow Request](https://hl7.org/fhir/R4/workflow.html#request).

O recurso MedicationRequest permite solicitar apenas um único medicamento. Se um fluxo de trabalho exigir solicitar vários itens ao mesmo tempo, isso é feito usando várias instâncias deste recurso. Essas instâncias podem ser vinculadas de formas diferentes, dependendo das necessidades do fluxo de trabalho. Para orientação, consulte [o padrão Request](https://hl7.org/fhir/R4/request.html#compound).

#### MedicationAdministration

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/medicationadministration.html)

Este recurso abrange a administração de todos os medicamentos e vacinas. Consulte o recurso/perfil [Immunization](https://hl7.org/fhir/R4/immunization.html) para o tratamento de vacinas. Ele será usado principalmente em ambientes de cuidado (incluindo internação) para registrar administrações de medicamentos, incluindo autoadministração de medicamentos orais, injeções, ajustes intravenosos etc. Também pode ser usado em ambientes ambulatoriais para registrar injeções para alergia e outras administrações que não são imunizações. Em alguns casos, pode ser usado para relatos de atenção domiciliar, como o registro de insulina autoadministrada ou até administrada por um dispositivo.

MedicationAdministration é um recurso de evento do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

#### MedicationDispense

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/medicationdispense.html)

Este recurso abrange o fornecimento de medicamentos a um paciente. Exemplos incluem a dispensação e a retirada em uma farmácia ambulatorial ou comunitária, a dispensação de medicamentos específicos de um paciente da farmácia hospitalar para a ala, bem como a entrega de uma única dose do estoque da ala a um paciente para consumo. A dispensação de medicamento é o resultado de um sistema de farmácia respondendo a uma prescrição.

MedicationDispense é um recurso de evento do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

#### MedicationStatement

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/medicationstatement.html)

Os usos comuns incluem:

- o registro de drogas sem prescrição e/ou recreativas
- o registro da lista de medicamentos em uso na admissão hospitalar
- a síntese dos "medicamentos ativos" de um paciente em um perfil do paciente

Um MedicationStatement pode ser usado para registrar abuso de substâncias ou o uso de outros agentes, como tabaco ou álcool. Isso normalmente seria feito se a intenção for incluir essas substâncias na verificação do suporte à decisão clínica (por exemplo, verificação de interações) e como parte de uma lista de medicamentos ativos. Se a intenção for preencher a história social e/ou incluir informações adicionais (por exemplo, desejo de parar, quantidade por dia, efeitos negativos na saúde), é melhor registrar como uma Observation, que poderia então ser usada para preencher a história social.

Este recurso não produz uma lista de medicamentos, mas produz declarações individuais de medicamentos que podem ser usadas no recurso List para construir vários tipos de listas de medicamentos. Observe que outras listas de medicamentos também podem ser construídas a partir dos outros recursos de farmácia (por exemplo, MedicationRequest, MedicationAdministration).

Uma declaração de medicamento (medication statement) não faz parte da sequência prescrever -> dispensar -> administrar, mas é um relato, feito por um paciente, por uma pessoa próxima ou por um clínico, de que uma ou mais das ações de prescrever, dispensar ou administrar ocorreu, resultando na crença de que o paciente está usando, usou ou vai usar um determinado medicamento.

MedicationStatement é um recurso de evento do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

#### Medication

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/medication.html)

Representar medicamentos na maioria dos ambientes de saúde é uma questão de identificar um item em uma lista e, então, transmitir uma referência ao item selecionado, seja para um recurso relacionado ao paciente, seja para outras aplicações. Informações adicionais sobre o medicamento muitas vezes são fornecidas para verificação humana, mas uma representação completa dos detalhes de composição e eficácia do medicamento é transmitida por referência a dicionários de medicamentos, por meio dos códigos que eles definem. Há algumas ocasiões em que é necessário identificar um pouco mais de detalhe, como quando a dispensação de uma embalagem que contém um determinado medicamento exige identificar ao mesmo tempo o medicamento e a embalagem. Há também algumas ocasiões (por exemplo, formulações personalizadas) em que a composição de um medicamento precisa ser representada. Nesses casos, os ingredientes do medicamento têm de ser especificados junto com a quantidade contida, embora o recurso Medication não forneça todos os detalhes.

O recurso Medication permite que os medicamentos sejam caracterizados pela forma farmacêutica e pelo ingrediente (ou ingredientes), bem como pela forma como são embalados. O medicamento incluirá o(s) ingrediente(s) e sua(s) concentração(ões), e a embalagem pode incluir a quantidade (por exemplo, número de comprimidos, volume etc.) contida em um determinado recipiente (por exemplo, 100 cápsulas de amoxicilina 500 mg por frasco).

O recurso Medication pode ser usado para descrever um produto manipulado (também chamado de extemporâneo ou magistral), fabricado pela farmácia no momento da dispensação. Nesse caso, haverá vários ingredientes, que normalmente são substâncias químicas de base (por exemplo, hidrocortisona em pó), e pode haver outros ingredientes que são produtos industrializados (por exemplo, Glaxal Base).

Quando um medicamento inclui uma embalagem, podem ser fornecidos mais detalhes sobre a composição. Uma embalagem tem um recipiente (caixa embalada a vácuo, pote etc.) e uma lista dos produtos ou de outras embalagens que estão dentro dela.

Este recurso é referenciado por [ActivityDefinition](https://hl7.org/fhir/R4/activitydefinition.html#ActivityDefinition), [AdverseEvent](https://hl7.org/fhir/R4/adverseevent.html#AdverseEvent), [CarePlan](https://hl7.org/fhir/R4/careplan.html#CarePlan), [CatalogEntry](https://hl7.org/fhir/R4/catalogentry.html#CatalogEntry), [ChargeItem](https://hl7.org/fhir/R4/chargeitem.html#ChargeItem), [ChargeItemDefinition](https://hl7.org/fhir/R4/chargeitemdefinition.html#ChargeItemDefinition), [Flag](https://hl7.org/fhir/R4/flag.html#Flag), [Group](https://hl7.org/fhir/R4/group.html#Group), ele mesmo, [MedicationAdministration](https://hl7.org/fhir/R4/medicationadministration.html#MedicationAdministration), [MedicationDispense](https://hl7.org/fhir/R4/medicationdispense.html#MedicationDispense), [MedicationKnowledge](https://hl7.org/fhir/R4/medicationknowledge.html#MedicationKnowledge), [MedicationRequest](https://hl7.org/fhir/R4/medicationrequest.html#MedicationRequest), [MedicationStatement](https://hl7.org/fhir/R4/medicationstatement.html#MedicationStatement), [MedicinalProductContraindication](https://hl7.org/fhir/R4/medicinalproductcontraindication.html#MedicinalProductContraindication), [MedicinalProductIndication](https://hl7.org/fhir/R4/medicinalproductindication.html#MedicinalProductIndication), [MedicinalProductInteraction](https://hl7.org/fhir/R4/medicinalproductinteraction.html#MedicinalProductInteraction), [MedicinalProductUndesirableEffect](https://hl7.org/fhir/R4/medicinalproductundesirableeffect.html#MedicinalProductUndesirableEffect), [Procedure](https://hl7.org/fhir/R4/procedure.html#Procedure), [SupplyDelivery](https://hl7.org/fhir/R4/supplydelivery.html#SupplyDelivery) e [SupplyRequest](https://hl7.org/fhir/R4/supplyrequest.html#SupplyRequest).

#### MedicationKnowledge

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicationknowledge.html)

Observe que este conteúdo é preliminar e não passou pela revisão adequada dos grupos de trabalho competentes.

Este recurso apoia casos de uso de criação e consulta de informações sobre medicamentos, incluindo atributos como classificações de medicamentos, imagens de medicamentos, custos e/ou coberturas de medicamentos etc. Este recurso pode ser usado para retornar informações sobre medicamentos como parte de um formulário (formulary) ou de um catálogo.

Este recurso é referenciado por ele mesmo.

#### Immunization

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/immunization.html)

O recurso Immunization se destina a cobrir o registro da administração atual e histórica de vacinas a pacientes, em todas as disciplinas de saúde, em todos os ambientes de cuidado e em todas as regiões. Isso inclui a imunização de humanos e de animais, mas não inclui a administração de agentes que não são vacinas, mesmo aqueles que possam ter, ou que alegam ter, efeitos imunológicos. Embora os termos "imunização" e "vacinação" não sejam clinicamente idênticos, para os fins dos recursos FHIR eles são usados como sinônimos.

Além disso, espera-se que o recurso Immunization cubra conceitos-chave relacionados à criação, revisão e consulta do histórico de imunização de um paciente. Acredita-se que este recurso — por meio de consulta ao grupo de trabalho Public Health — atenda aos principais casos de uso e requisitos de informação definidos no guia de implementação de imunização existente do [HL7 v2](http://www.hl7.org/implement/standards/product_brief.cfm?product_id=185), no domínio POIZ do [HL7 v3](https://www.hl7.org/implement/standards/product_brief.cfm?product_id=186) e no Immunization Domain Analysis Model.

#### ImmunizationEvaluation

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/immunizationevaluation.html)

O recurso ImmunizationEvaluation se destina a cobrir a comunicação dos resultados da avaliação de um evento de administração de vacina (documentado usando o recurso Immunization) em relação a um conjunto de recomendações publicadas (protocolos). Avaliar as doses administradas no histórico de imunização de um paciente é central para garantir que o paciente esteja totalmente protegido contra doenças evitáveis por vacinação. É também um pré-requisito necessário para gerar um conjunto personalizado de recomendações de imunização para o paciente.

#### ImmunizationRecommendation

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/immunizationrecommendation.html)

O recurso ImmunizationRecommendation se destina a cobrir a comunicação das recomendações e do status de imunização de um determinado paciente, em todas as disciplinas de saúde, em todos os ambientes de cuidado e em todas as regiões. O conjunto de recomendações personalizadas (para o paciente) se baseia na comparação do histórico de imunização do paciente com um conjunto de recomendações publicadas (protocolos).

Além disso, espera-se que o recurso ImmunizationRecommendation cubra conceitos-chave relacionados à consulta das recomendações e do status de imunização de um paciente. Acredita-se que este recurso — por meio de consulta ao grupo de trabalho Public Health — atenda aos principais casos de uso e requisitos de informação definidos no domínio POIZ do [HL7 v3](https://www.hl7.org/implement/standards/product_brief.cfm?product_id=186) e no Immunization Domain Analysis Model.

### Care Provision (Prestação de cuidados)

#### CarePlan

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/careplan.html)

CarePlan é um dos recursos de [solicitação (request)](https://hl7.org/fhir/R4/workflow.html#request) da especificação de [workflow](https://hl7.org/fhir/R4/workflow.html) do FHIR.

Os planos de cuidado são usados em muitas áreas da saúde, com uma variedade de escopos. Eles podem ser tão simples quanto um clínico geral acompanhando quando o seu paciente deve tomar a próxima dose da vacina antitetânica, até um plano detalhado para um paciente oncológico que abrange dieta, quimioterapia, radioterapia, exames laboratoriais e aconselhamento, com relações detalhadas de tempo, pré-condições e metas. Eles podem ser usados no cuidado veterinário ou na pesquisa clínica para descrever o cuidado de um rebanho ou de outra coleção de animais. Na saúde pública, podem descrever campanhas de educação ou de imunização.

Este recurso adota uma abordagem intermediária quanto à complexidade. Ele registra detalhes básicos sobre quem está envolvido e quais ações são pretendidas, sem lidar com dados discretos sobre dependências e relações de tempo. Esses podem ser suportados, quando necessário, usando o mecanismo de extensões.

O escopo dos planos de cuidado pode variar muito. Exemplos incluem:

- planos de cuidado multidisciplinares e entre organizações; por exemplo, um plano oncológico que inclui o oncologista, a equipe de enfermagem domiciliar, a farmácia e outros
- planos para manejar doença(s)/condição(ões) específica(s) (por exemplo, plano nutricional para um paciente após ressecção intestinal, plano neurológico após traumatismo craniano, plano pré-natal, plano pós-parto, plano de manejo do luto etc.)
- planos gerados por suporte à decisão seguindo diretrizes de prática específicas (por exemplo, plano de cuidado de AVC, plano de diabetes, prevenção de quedas etc.)
- planos mantidos pelo próprio paciente ou escritos pelo cuidador, que identificam suas metas e um entendimento integrado das ações a serem tomadas

Este recurso pode ser usado para representar tanto planos propostos (por exemplo, recomendações de um motor de suporte à decisão ou retornadas como parte de um relatório de consulta) quanto planos ativos. A natureza do plano é comunicada pelo status. Alguns sistemas podem precisar filtrar os CarePlans para garantir que apenas os planos apropriados sejam expostos em uma determinada interface de usuário.

#### CareTeam

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/careteam.html)

O CareTeam inclui todas as pessoas, equipes e organizações que planejam participar da coordenação e da prestação de cuidados a um único paciente ou a um grupo (como um casal em terapia ou um grupo de apoio). O CareTeam também pode ser atribuído pela organização sem um sujeito em contexto, como uma equipe de código azul ou uma equipe de resposta a emergências. Isso não se limita a profissionais, podendo incluir outros cuidadores, como membros da família, tutores, o próprio paciente ou outros. A equipe de cuidado, dependendo de onde for usada, pode incluir membros específicos de um determinado plano de cuidado, de um episódio ou de um encontro, ou pode refletir todos os membros conhecidos da equipe nessas perspectivas. O CareTeam de um indivíduo pode ser dinâmico ao longo do tempo, de modo que os membros da equipe podem ser transitórios, como em uma equipe de reabilitação.

#### Goal

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/goal.html)

Uma meta (Goal) na prestação de serviços de saúde geralmente é um estado de saúde desejado, expresso, a ser alcançado por um sujeito do cuidado (ou família/grupo) ao longo de um período ou em um momento específico. Esse estado de saúde-alvo desejado pode ser alcançado como resultado de intervenção(ões) de saúde ou da recuperação natural ao longo do tempo. Por exemplo:

- Uma meta de um plano para uma condição como diabetes pode especificar o(s) desfecho(s) desejado(s) (por exemplo, nível de HbA1c ≤ 5,6% em 3 meses) como resultado de intervenções como terapia medicamentosa, manejo nutricional e/ou aumento da atividade física.
- Uma meta de um procedimento pode ser atingir o objetivo pretendido do procedimento (por exemplo, trocas de curativo úmido-seco duas vezes ao dia; meta: ferida completamente cicatrizada em 2 semanas) ou prevenir uma complicação não intencional (por exemplo, reposicionar o paciente a cada duas horas: meta de manter a integridade da pele).

As metas podem tratar da prevenção de doenças, da cura ou atenuação de uma condição, do prolongamento da vida ou do alívio da dor e do desconforto.

Quando se trata de grupos, as metas também podem refletir o estado de saúde, como a redução de comportamentos de dependência. No entanto, também podem refletir objetivos de saúde da população, como educação, rastreamento etc.

As metas organizacionais normalmente não são específicas de um estado de saúde, mas podem identificar alvos de medição, como controle de infecções, gestão de custos, satisfação do paciente etc.

#### ServiceRequest

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/servicerequest.html)

**Este recurso é um recurso de solicitação (request) do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html).

ServiceRequest é um registro de uma solicitação de um procedimento, diagnóstico ou outro serviço a ser planejado, proposto ou realizado — conforme distinguido pelo valor do campo `ServiceRequest.intent` — com um paciente ou nele. O procedimento levará a um [Procedure](https://hl7.org/fhir/R4/procedure.html) ou a um [DiagnosticReport](https://hl7.org/fhir/R4/diagnosticreport.html), que por sua vez pode referenciar uma ou mais [Observations](https://hl7.org/fhir/R4/observation.html), que resumem a realização dos procedimentos e a documentação associada, como observações, imagens e achados relevantes para o tratamento/manejo do sujeito. Este recurso pode ser usado para compartilhar informações relevantes necessárias para apoiar um encaminhamento ou um pedido de transferência de cuidado de um profissional ou organização para outro, quando um paciente precisa ser encaminhado a outro prestador para uma consulta / segunda opinião e/ou para o manejo de curto ou longo prazo de uma ou mais questões ou problemas de saúde.

Exemplos incluem:

- exames/estudos diagnósticos
- procedimentos endoscópicos
- aconselhamento
- biópsias
- terapias (por exemplo, fisioterapia, terapia social, psicológica)
- cirurgias ou procedimentos (exploratórios)
- exercícios
- consultas e avaliações com especialistas
- serviços comunitários
- serviços de enfermagem
- revisão de medicamentos pelo farmacêutico, e
- outras intervenções clínicas.

Os procedimentos podem ser realizados por um profissional de saúde, por um amigo ou parente ou, em alguns casos, pelo próprio paciente.

A intenção principal do ServiceRequest é apoiar o pedido de procedimentos para um paciente (o que inclui pacientes não humanos na medicina veterinária). No entanto, em muitos contextos, os processos relacionados à saúde incluem a realização de investigações diagnósticas em grupos de sujeitos, em dispositivos envolvidos na prestação de cuidados de saúde e até em locais do ambiente, como dutos, corpos d'água etc. O ServiceRequest dá suporte a todos esses usos. A solicitação de serviço pode representar um pedido registrado por um profissional em um sistema CPOE (prescrição eletrônica), bem como uma proposta feita por um sistema de suporte à decisão clínica (CDS) com base no registro clínico e no contexto de cuidado do paciente. Procedimentos planejados referenciados por um [CarePlan](https://hl7.org/fhir/R4/careplan.html) também podem ser representados por este recurso.

O fluxo de trabalho geral que este recurso facilita é o seguinte: um sistema clínico cria uma solicitação de serviço. A solicitação de serviço é então acessada por, ou trocada com, um sistema — talvez por meio de intermediários — que representa uma organização (por exemplo, serviço de diagnóstico ou de imagem, equipe cirúrgica, departamento de fisioterapia) capaz de realizar o procedimento. A organização que recebe a solicitação de serviço, depois de aceitá-la, atualiza a solicitação à medida que o trabalho é realizado e, por fim, emite um laudo que referencia as solicitações que atendeu.

O recurso ServiceRequest permite solicitar apenas um único procedimento. Se um fluxo de trabalho exigir solicitar vários procedimentos ao mesmo tempo, isso é feito usando várias instâncias deste recurso. Essas instâncias podem ser vinculadas de formas diferentes, dependendo das necessidades do fluxo de trabalho. Para orientação, consulte o [padrão Request](https://hl7.org/fhir/R4/request.html).

#### NutritionOrder

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/nutritionorder.html)

**Este recurso é um recurso de *solicitação* (request) do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html). O grupo de trabalho Orders and Observation pretende alinhar este recurso com o padrão de workflow dos [recursos de *solicitação*](https://hl7.org/fhir/R4/workflow.html).**

O recurso NutritionOrder descreve uma solicitação de dietas orais (incluindo dietas gerais, como a dieta geral saudável, ou dietas terapêuticas, como carboidrato consistente, 2 gramas de sódio ou restrição de líquidos), suplementos nutricionais orais (como bebidas pré-embaladas nutricionalmente completas), nutrição enteral (alimentação por sonda) e fórmulas infantis, que regem a distribuição de alimentos e produtos nutricionais usados para alimentar pacientes em regime de internação. Ele não abrange pedidos de nutrição parenteral (IV), que normalmente são atendidos pela farmácia. Esses pedidos de nutrição são combinados com informações sobre as alergias e intolerâncias alimentares do paciente e suas preferências alimentares étnicas ou culturais (por exemplo, kosher ou vegetariana), para informar a equipe de saúde sobre o tipo, a textura e/ou a quantidade de alimentos que o paciente deve receber ou consumir.

Os pedidos de nutrição enteral se distinguem dos suplementos porque têm alguns atributos únicos e normalmente incluem informações de administração, enquanto os suplementos nutricionais orais podem simplesmente ser fornecidos (por exemplo, em ambientes de atenção domiciliar ou ambulatoriais). Em um caso simples, o solicitante pode designar o tipo de produto, o nome do produto e a via de administração, junto com instruções em texto livre, sem ter que preencher os detalhes estruturados adicionais.

Este recurso se destina a ser usado por prestadores de várias especialidades, como médicos, nutricionistas ou fonoaudiólogos. Um prestador pode simplesmente pedir uma dieta oral com o elemento básico, como a dieta geral saudável. Outro prestador, com base no seu escopo de atuação, pode usar outros elementos para comunicar necessidades terapêuticas adicionais ou preferências do paciente. A opcionalidade incluída dá ao prestador que faz o pedido a capacidade de escrever um pedido simples de dieta oral, suplemento nutricional ou fórmula, com requisitos mínimos além de especificar o produto de dieta, suplemento ou fórmula, mas também permite fornecer informações mais detalhadas, que podem ser complementadas por um nutricionista ou especialista em nutrição. Por exemplo, um médico pode pedir uma dieta com 2 g de sódio. Um fonoaudiólogo, com base nos resultados de uma avaliação de deglutição, pede então uma textura modificada mecanicamente, com líquidos de consistência néctar.

#### VisionPrescription

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/visionprescription.html)

O recurso VisionPrescription se destina a apoiar os requisitos de informação de uma prescrição de óculos e lentes de contato para um paciente. Lentes ópticas corretivas são consideradas uma substância controlada e, por isso, normalmente é exigida uma prescrição para o fornecimento de lentes específicas para um paciente.

Prescrições de visão só podem ser emitidas por prestadores que tenham o diagnóstico óptico dentro do seu escopo de atuação, normalmente oftalmologistas e optometristas. A prescrição é uma autorização com prazo limitado, normalmente de dois anos, para o fornecimento de um número ilimitado de lentes, óculos ou lentes de contato que estejam de acordo com a especificação autorizada, por prestadores que tenham o fornecimento de lentes dentro do seu escopo de atuação, normalmente oftalmologistas, optometristas e ópticos.

As seguradoras de saúde normalmente exigem uma cópia da prescrição para garantir que um profissional da visão examinou o paciente e que o grau das lentes ultrapassa um certo mínimo, como ±0,75 dioptria, para ter direito a reembolso pela cobertura do seguro.

O recurso VisionPrescription é um recurso de "solicitação" (request) do ponto de vista do workflow do FHIR — veja [Workflow Request](https://hl7.org/fhir/R4/workflow.html#request).

**Informações adicionais**

Informações adicionais sobre os recursos que transmitem o conteúdo e o uso de reivindicações eletrônicas (claims) podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.

#### RiskAssessment

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/riskassessment.html)

**Este recurso é um recurso de *evento* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Event](https://hl7.org/fhir/R4/workflow.html#event).

Este recurso registra desfechos previstos para um paciente ou uma população com base em informações de origem. Exemplos incluem:

- uma declaração de prognóstico para uma condição específica
- risco de um desfecho de saúde (infarto, um tipo específico de câncer) com base em fatores de estilo de vida e/ou histórico familiar
- lista de riscos potenciais à saúde com base na análise genética de um paciente
- uma previsão das taxas de infecção de um surto em uma região geográfica, com base nas taxas de imunização

Este recurso pode ser usado para representar os resultados de ferramentas formais de pontuação/suporte à decisão que avaliam risco. Também pode ser usado para registrar a avaliação subjetiva de um profissional sobre o risco do paciente, com base em conhecimento existente e experiência anterior.

#### RequestGroup

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/requestgroup.html)

**Este recurso é um recurso de *solicitação* (request) do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Request](https://hl7.org/fhir/R4/workflow.html#request).

O recurso RequestGroup é usado para representar um grupo de atividades opcionais que podem ser realizadas para um paciente ou contexto específico. Este recurso muitas vezes, mas nem sempre, é o resultado de aplicar um [PlanDefinition](https://hl7.org/fhir/R4/plandefinition.html) específico a um determinado paciente. Fora as diferenças que ligam o RequestGroup a um sujeito e a um ambiente específicos, o elemento `actionDefinition` do PlanDefinition é idêntico ao elemento `action` do RequestGroup, o que permite usar as mesmas funcionalidades nos dois lugares para descrever a opcionalidade das atividades de um fluxo de trabalho e as relações entre elas.

RequestGroups podem conter grupos hierárquicos de ações, em que cada ação específica referencia a ação a ser realizada (em termos de um recurso de [Request](https://hl7.org/fhir/R4/workflow.html#request)), e cada grupo descreve comportamentos adicionais, relações e condições aplicáveis entre as ações do grupo como um todo.

### Request & Response (Solicitação e resposta)

#### Communication

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/communication.html)

Communication é um dos recursos de [evento (event)](https://hl7.org/fhir/R4/workflow.html#event) da especificação de [workflow](https://hl7.org/fhir/R4/workflow.html) do FHIR.

Este recurso é um registro de uma comunicação, mesmo que ela tenha sido planejada ou tenha falhado. Uma comunicação é a transmissão de informações de uma entidade, o remetente, para outra entidade, o destinatário. O remetente e os destinatários podem ser pacientes, profissionais, pessoas relacionadas, organizações ou dispositivos. Casos de uso de Communication incluem:

- um lembrete ou alerta entregue a um prestador responsável
- uma notificação registrada da enfermeira para o médico de plantão (ou qualquer outra pessoa especificada) de que a temperatura de um paciente ultrapassou um valor
- uma notificação a um órgão de saúde pública sobre um paciente que apresenta uma doença transmissível de notificação obrigatória a esse órgão
- material educativo para o paciente, enviado por um prestador a um paciente
- impossibilidade de entregar resultados laboratoriais ao médico solicitante

Casos de uso de comunicação não específicos de um paciente podem incluir:

- um chamado de enfermagem a partir do banheiro de um corredor
- um aviso de manutenção da bateria vindo de uma bomba (de infusão)

#### CommunicationRequest

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/communicationrequest.html)

CommunicationRequest é um dos recursos de [solicitação (request)](https://hl7.org/fhir/R4/workflow.html#request) da especificação de [workflow](https://hl7.org/fhir/R4/workflow.html) do FHIR.

Este recurso é um registro de uma solicitação para que uma comunicação seja realizada. Uma comunicação é a transmissão de informações de uma entidade, o remetente, para outra entidade, o destinatário. O solicitante pede ao remetente que envie o conteúdo (payload) ao destinatário. O remetente e os destinatários podem ser pacientes, profissionais, pessoas relacionadas, organizações e dispositivos. Usos de communication request incluem:

- um sistema computadorizado de suporte à decisão que solicita que um lembrete ou alerta seja entregue a um prestador responsável
- um médico que pede para ser notificado pela enfermeira se a temperatura de um paciente ultrapassar um valor
- um sistema de monitoramento ou um prestador que pede a um membro da equipe ou a um departamento que notifique um órgão de saúde pública sobre um paciente que apresenta uma doença transmissível de notificação obrigatória a esse órgão
- um sistema computadorizado de suporte à decisão que propõe enviar material educativo a um paciente

#### DeviceRequest

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/devicerequest.html)

**Nota de uso experimental (Trial-Use):** em termos de escopo e uso, os grupos de trabalho Orders and Observations querem chamar a atenção de revisores e implementadores para a seguinte questão:

1. Estamos buscando a opinião da comunidade de implementação sobre combinar ou não DeviceRequest e [VisionPrescription](https://hl7.org/fhir/R4/visionprescription.html) no R4. O elemento [parameters](https://hl7.org/fhir/R4/devicerequest-definitions.html#parameters) foi adicionado ao DeviceRequest para representar detalhes personalizados no pedido de dispositivos. Com essa mudança, o VisionPrescription se sobrepõe significativamente ao DeviceRequest. Para ilustrar isso, os exemplos [devicerequest-left-lens](https://hl7.org/fhir/R4/devicerequest-left-lens.html) e [devicerequest-right-lens](https://hl7.org/fhir/R4/devicerequest-right-lens.html) se baseiam no [exemplo geral de óculos](https://hl7.org/fhir/R4/visionprescription-example.html) do VisionPrescription.

**Este recurso é um recurso de *solicitação* (request) do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html).**

Este recurso descreve a solicitação de uso de um dispositivo por um paciente. O dispositivo pode ser qualquer dispositivo pertinente especificado no recurso Device. Exemplos de dispositivos que podem ser solicitados incluem cadeira de rodas, aparelhos auditivos ou uma bomba de insulina. A solicitação pode levar à dispensação do dispositivo ao paciente ou para uso pelo paciente.

A solicitação de uso de dispositivo pode representar um pedido ou uma prescrição registrada por um profissional em um sistema CPOE ou uma proposta feita por um sistema de suporte à decisão clínica (CDS) com base no registro clínico e no contexto de cuidado do paciente.

#### DeviceUseStatement

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/deviceusestatement.html)

**Estes recursos ainda não passaram pela revisão adequada dos grupos PC, CQI, CDS e OO. No momento, devem ser considerados apenas como propostas preliminares de recursos para possível submissão. Este recurso é um recurso de *evento* do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html). O grupo de trabalho Orders and Observation pretende alinhar este recurso com o padrão de workflow dos [recursos de *evento*](https://hl7.org/fhir/R4/workflow.html#event).**

Este recurso registra o uso de um dispositivo relacionado à saúde por um paciente. O registro é o resultado de um relato de uso feito pelo paciente, por outro prestador ou por uma pessoa relacionada. O recurso pode ser usado para anotar o uso de um dispositivo assistivo, como uma cadeira de rodas ou um aparelho auditivo, de um contraceptivo, como um dispositivo intrauterino, ou de outros dispositivos implantados, como um marca-passo.

#### GuidanceResponse

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/guidanceresponse.html)

O recurso GuidanceResponse é usado para representar o resultado da chamada a um serviço de suporte à decisão. Ele fornece um contêiner para o status da resposta, quaisquer avisos ou mensagens retornados pelo serviço, bem como quaisquer dados de saída do serviço e quaisquer ações sugeridas a serem realizadas.

Casos de uso do recurso GuidanceResponse incluem:

- manter um registro de solicitações de serviço anteriores, incluindo a capacidade de referenciar o contexto da solicitação, como o estado da doença
- representar requisitos de dados adicionais para solicitações de serviço posteriores
- representar a notificação e o registro de casos de saúde pública
- compartilhar os resultados da orientação de suporte à decisão e a determinação da obrigatoriedade de notificação com clínicos e órgãos de saúde pública

Além disso, o recurso GuidanceResponse está alinhado com a estrutura de resposta do CDS Hooks e, assim, fornece um mecanismo para registrar os resultados de interações CDS Hooks. Para uma discussão detalhada de como o recurso GuidanceResponse pode ser usado para esse fim, consulte o tópico [Evaluation](https://hl7.org/fhir/R4/clinicalreasoning-cds-on-fhir.html#evaluation) no módulo Clinical Reasoning.

#### SupplyRequest

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/supplyrequest.html)

**Nota de uso experimental (Trial-Use):** em termos de escopo e uso, os grupos de trabalho Orders and Observations querem chamar a atenção de revisores e implementadores para as seguintes questões e mudanças.

1. Estamos buscando a opinião da comunidade de implementação sobre combinar ou não SupplyRequest e [DeviceRequest](https://hl7.org/fhir/R4/devicerequest.html) no R4.
2. O elemento [parameters](https://hl7.org/fhir/R4/supplyrequest-definitions.html#parameters) foi adicionado ao SupplyRequest para representar detalhes personalizados no pedido de dispositivos.

Comentários são bem-vindos [aqui](http://hl7.org/fhir-issues).

**Este recurso é um recurso de *solicitação* (request) do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html). O grupo de trabalho Orders and Observation pretende alinhar este recurso com o padrão de workflow dos [recursos de *solicitação*](https://hl7.org/fhir/R4/workflow.html).**

O escopo do recurso SupplyRequest é o registro da solicitação de suprimentos usados no processo de cuidado à saúde. Isso inclui os suprimentos usados especificamente no tratamento de pacientes, bem como a movimentação de suprimentos dentro de uma instituição (transportar um conjunto de suprimentos do almoxarifado para uma unidade de serviço, como o posto de enfermagem). Este recurso não inclui o fornecimento de serviços de transporte.

O recurso SupplyRequest permite solicitar apenas um único item. Se um fluxo de trabalho exigir solicitar vários itens ao mesmo tempo, isso é feito usando várias instâncias deste recurso. Essas instâncias podem ser vinculadas de formas diferentes, dependendo das necessidades do fluxo de trabalho. Para orientação, consulte [o padrão Request](https://hl7.org/fhir/R4/request.html#compound).

#### SupplyDelivery

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/supplydelivery.html)

**Este recurso é um recurso de *evento* do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html). O grupo de trabalho Orders and Observation pretende alinhar este recurso com o padrão de workflow dos [recursos de *evento*](https://hl7.org/fhir/R4/workflow.html#event).**

O escopo do recurso supply são os suprimentos usados no processo de cuidado à saúde. Isso inclui os suprimentos usados especificamente no tratamento de pacientes, bem como a movimentação de suprimentos dentro de uma instituição (transportar um conjunto de suprimentos do almoxarifado para uma unidade de serviço, como o posto de enfermagem). Este recurso não inclui o fornecimento de serviços de transporte.

---

## Financial (Financeiro)

### Support (Apoio)

#### Coverage

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/coverage.html)

O recurso Coverage se destina a fornecer os identificadores e descritores de alto nível de um plano de seguro — normalmente as informações que aparecem em uma carteirinha do plano —, que pode ser usado para pagar, em parte ou no todo, a prestação de produtos e serviços de saúde.

Este recurso também pode ser usado para registrar o "SelfPay" (pagamento próprio), quando um indivíduo ou uma organização que não é uma seguradora assume a responsabilidade pelo pagamento de uma parte dos custos de saúde. O pagamento próprio não deve ser confundido com ser o fiador da conta do paciente.

O recurso Coverage é um recurso de "evento" (event) do ponto de vista do workflow do FHIR — veja [Workflow Request](https://hl7.org/fhir/R4/workflow.html#event).

> Nota da tradução: o texto do link no original diz "Workflow Request", mas o link aponta para a seção Event, coerente com a frase.

#### CoverageEligibilityRequest

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/coverageeligibilityrequest.html)

O CoverageEligibilityRequest faz uma solicitação a uma seguradora, pedindo que ela forneça, na forma de um CoverageEligibilityResponse, informações sobre: (validação) se a(s) cobertura(s) especificada(s) é(são) válida(s) e está(ão) em vigor; (descoberta) quais coberturas a seguradora tem para o paciente especificado; (benefícios) os benefícios oferecidos pela cobertura; se existem benefícios na(s) cobertura(s) especificada(s) para classes específicas de serviços e produtos; e (requisitos de autorização) se é necessária autorização prévia e, nesse caso, quais informações podem ser exigidas nessa autorização prévia, para as classes de serviço ou os serviços especificados.

O recurso CoverageEligibilityRequest é um recurso de "evento" (event) do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

**Informações adicionais**

Informações adicionais sobre o conteúdo e o uso da elegibilidade eletrônica de cobertura podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.
- [Subrogation](https://hl7.org/fhir/R4/financial-module.html#subrogation) (sub-rogação): como os eClaims podem tratar as coberturas de seguro do paciente quando outra seguradora, e não o prestador, vai liquidar a reivindicação e potencialmente recuperar custos junto às coberturas especificadas.
- [Coordination of Benefit](https://hl7.org/fhir/R4/financial-module.html#cob) (coordenação de benefícios): como os eClaims podem tratar várias coberturas de seguro do paciente.
- [Batches](https://hl7.org/fhir/R4/financial-module.html#batch) (lotes): como os eClaims podem tratar lotes de elegibilidade, reivindicações e respostas.
- [Attachments and Supporting Information](https://hl7.org/fhir/R4/financial-module.html#attachments) (anexos e informações de apoio): como os eClaims podem tratar o fornecimento de informações de apoio, seja por conteúdo ou por referência, dentro do recurso eClaim quando enviado ao pagador, ou mais tarde em um recurso que se refere ao recurso eClaim em questão. Isso inclui como os pagadores solicitam informações de apoio adicionais aos prestadores.

#### CoverageEligibilityResponse

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/coverageeligibilityresponse.html)

O recurso CoverageEligibilityResponse fornece detalhes de elegibilidade e do plano, resultantes do processamento de um recurso CoverageEligibilityRequest. Ele combina informações-chave de um pagador sobre se uma Coverage está em vigor e, opcionalmente, a natureza dos detalhes de benefícios da apólice, bem como a possibilidade de a seguradora indicar se o seguro oferece benefícios para os tipos de serviço solicitados ou se exige autorização prévia e, nesse caso, quais informações de apoio podem ser exigidas.

O recurso CoverageEligibilityResponse é um recurso de "evento" (event) do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

**Informações adicionais**

Informações adicionais sobre o conteúdo e o uso da elegibilidade eletrônica de cobertura podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.
- [Subrogation](https://hl7.org/fhir/R4/financial-module.html#subrogation) (sub-rogação): como os eClaims podem tratar as coberturas de seguro do paciente quando outra seguradora, e não o prestador, vai liquidar a reivindicação e potencialmente recuperar custos junto às coberturas especificadas.
- [Coordination of Benefit](https://hl7.org/fhir/R4/financial-module.html#cob) (coordenação de benefícios): como os eClaims podem tratar várias coberturas de seguro do paciente.
- [Batches](https://hl7.org/fhir/R4/financial-module.html#batch) (lotes): como os eClaims podem tratar lotes de elegibilidade, reivindicações e respostas.
- [Attachments and Supporting Information](https://hl7.org/fhir/R4/financial-module.html#attachments) (anexos e informações de apoio): como os eClaims podem tratar o fornecimento de informações de apoio, seja por conteúdo ou por referência, dentro do recurso eClaim quando enviado ao pagador, ou mais tarde em um recurso que se refere ao recurso eClaim em questão. Isso inclui como os pagadores solicitam informações de apoio adicionais aos prestadores.

#### EnrollmentRequest

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/enrollmentrequest.html)

**Este recurso ainda não passou pela revisão adequada do grupo FM (Financial Management). No momento, é um "esboço" (stub), sabidamente incompleto, e deve ser considerado um rascunho.**

O recurso EnrollmentRequest permite a inclusão e a exclusão de titulares do plano e de seus dependentes em uma cobertura de seguro saúde.

"Todo" (a fazer) — o restante da seção não tem texto na especificação R4.

#### EnrollmentResponse

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/enrollmentresponse.html)

**Este recurso ainda não passou pela revisão adequada do grupo FM (Financial Management). No momento, é um "esboço" (stub), sabidamente incompleto, e deve ser considerado um rascunho.**

O recurso EnrollmentResponse fornece detalhes de inscrição e do plano, resultantes do processamento de um recurso Enrollment.

### Billing (Faturamento)

#### Claim

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/claim.html)

O Claim é usado por prestadores e pagadores (seguradoras) para trocar as informações financeiras, e as informações clínicas de apoio, relativas à prestação de serviços de saúde, com os pagadores, e para enviar relatórios a órgãos reguladores e a empresas que fornecem análise de dados. Os usos principais deste recurso são apoiar os eClaims — a troca de informações relativas à prestação proposta ou real de bens e serviços relacionados à saúde para os pacientes, com seus pagadores de benefícios, seguradoras e programas nacionais de saúde —, para o planejamento do pagamento do tratamento e o reembolso.

O recurso Claim é um recurso de "solicitação" (request) do ponto de vista do workflow do FHIR — veja [Workflow Request](https://hl7.org/fhir/R4/workflow.html#request).

O recurso Claim pode ser interpretado de forma diferente dependendo do uso pretendido (e o elemento Claim.use contém o código que o indica):

- claim (reivindicação/conta) — quando a prestação de bens e serviços está **concluída** e se busca a análise (adjudication) pelo plano e o pagamento.
- preauthorization (autorização prévia) — quando a prestação de bens e serviços é **proposta** e se deseja a autorização e/ou a reserva de fundos.
- predetermination (pré-determinação) — quando a prestação de bens e serviços é **explorada** para determinar quais serviços podem ser cobertos e em que valor. Essencialmente, uma reivindicação do tipo "e se".

O Claim também suporta:

- uma hierarquia de até 3 níveis de bens, produtos e serviços, para apoiar desde faturamentos simples até complexos.
- vários programas de seguro organizados em uma sequência de coordenação de benefícios, para permitir a troca com coberturas de seguro primária, secundária, terciária etc.
- cessão de benefício — pode-se pedir que o benefício seja direcionado ao titular, ao prestador ou a outra parte.

**Mapeamento para outras especificações de Claim:** os mapeamentos para UB04 e CMS1500 são mantidos atualmente pelo grupo de trabalho Financial Management e estão disponíveis em [https://confluence.hl7.org/display/FM/FHIR+Resource+Development](https://confluence.hl7.org/display/FM/FHIR+Resource+Development). Mapeamentos para outras especificações podem ser disponibilizados quando as restrições de propriedade intelectual permitirem.

**Informações adicionais**

Informações adicionais sobre o conteúdo e o uso de reivindicações eletrônicas podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.
- [Secondary Use of Resources](https://hl7.org/fhir/R4/financial-module.html#secondary-use) (uso secundário de recursos): como recursos como Claim e ExplanationOfBenefit podem ser usados para relatórios e troca de dados para análise, e não apenas para a troca de eClaims entre prestadores e pagadores.
- [Subrogation](https://hl7.org/fhir/R4/financial-module.html#subrogation) (sub-rogação): como os eClaims podem tratar as coberturas de seguro do paciente quando outra seguradora, e não o prestador, vai liquidar a reivindicação e potencialmente recuperar custos junto às coberturas especificadas.
- [Coordination of Benefit](https://hl7.org/fhir/R4/financial-module.html#cob) (coordenação de benefícios): como os eClaims podem tratar várias coberturas de seguro do paciente.
- [Batches](https://hl7.org/fhir/R4/financial-module.html#batch) (lotes): como os eClaims podem tratar lotes de elegibilidade, reivindicações e respostas.
- [Attachments and Supporting Information](https://hl7.org/fhir/R4/financial-module.html#attachments) (anexos e informações de apoio): como os eClaims podem tratar o fornecimento de informações de apoio, seja por conteúdo ou por referência, dentro do recurso eClaim quando enviado ao pagador, ou mais tarde em um recurso que se refere ao recurso eClaim em questão. Isso também inclui como os pagadores podem solicitar informações de apoio adicionais aos prestadores.

#### ClaimResponse

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/claimresponse.html)

O recurso ClaimResponse fornece resultados de análise (adjudication) em nível de aplicação, ou um erro em nível de aplicação, que são o resultado do processamento de um recurso Claim enviado, em que esse Claim pode ser o correlato funcional de uma reivindicação (Claim), de uma pré-determinação ou de uma autorização prévia. Este recurso é a única resposta apropriada a um Claim que um sistema de processamento reconhece como um recurso Claim.

Esta é a resposta analisada a uma reivindicação, pré-determinação ou autorização prévia. A força do aspecto de pagamento da resposta corresponde à força da solicitação original. Para uma reivindicação (Claim), a análise indica o pagamento que se pretende fazer. Para uma autorização prévia, nenhum pagamento será de fato feito, mas fundos podem ser reservados para liquidar uma reivindicação enviada mais tarde. Para uma pré-determinação, nenhum pagamento será de fato feito, e não há garantia de que a análise de uma reivindicação enviada mais tarde corresponderá à análise fornecida; por exemplo, os fundos podem ter se esgotado nesse meio-tempo. Somente uma reivindicação real pode resultar em pagamento real.

O recurso ClaimResponse também pode ser retornado na resposta ao envio de: reanálise (re-adjudication) e estornos (reversals).

O recurso ClaimResponse é um recurso de "evento" (event) do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

**Informações adicionais**

Informações adicionais sobre o conteúdo e o uso de reivindicações eletrônicas podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.
- [Secondary Use of Resources](https://hl7.org/fhir/R4/financial-module.html#secondary-use) (uso secundário de recursos): como recursos como Claim, ClaimResponse e ExplanationOfBenefit podem ser usados para relatórios e troca de dados para análise, e não apenas para a troca de eClaims entre prestadores e pagadores.
- [Subrogation](https://hl7.org/fhir/R4/financial-module.html#subrogation) (sub-rogação): como os eClaims podem tratar as coberturas de seguro do paciente quando outra seguradora, e não o prestador, vai liquidar a reivindicação e potencialmente recuperar custos junto às coberturas especificadas.
- [Coordination of Benefit](https://hl7.org/fhir/R4/financial-module.html#cob) (coordenação de benefícios): como os eClaims podem tratar várias coberturas de seguro do paciente.
- [RealTime Exchange and Obtaining Deferred Responses](https://hl7.org/fhir/R4/financial-module.html#real-time) (troca em tempo real e obtenção de respostas adiadas): ClaimResponses podem ser obtidos por polling (consulta periódica) ou por REST do FHIR (SEARCH).
- [Attachments and Supporting Information](https://hl7.org/fhir/R4/financial-module.html#attachments) (anexos e informações de apoio): como os eClaims podem tratar o fornecimento de informações de apoio, seja por conteúdo ou por referência, dentro do recurso eClaim quando enviado ao pagador, ou mais tarde em um recurso que se refere ao recurso eClaim em questão. Isso também inclui como os pagadores podem solicitar informações de apoio adicionais aos prestadores.

#### Invoice

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/invoice.html)

Acompanhar informações financeiras é vital nos sistemas de administração de pacientes e de finanças da maioria das organizações de saúde. Uma fatura (invoice) é um documento financeiro emitido por um prestador de serviços de saúde a um paciente ou a um pagador, indicando os bens e serviços (ChargeItems) realizados, com suas quantidades e preços.

Exemplos de implementações:

- qualquer solução que acompanha informações de faturamento e precisa emitir faturas
- operadoras de seguro privado que querem entregar informações estruturadas aos pacientes para aumentar a transparência de custos
- aplicativos para pacientes que querem incluir informações sobre o valor e o motivo dos custos cobrados pelos serviços de saúde que o paciente recebeu

### Payment (Pagamento)

#### PaymentNotice

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/paymentnotice.html)

O recurso PaymentNotice indica o recurso para o qual o pagamento foi indicado e informa o status atual desse pagamento. O aviso de pagamento pode ser usado por prestadores e pagadores para informar ao prestador ou a órgãos reguladores a situação de um pagamento (cheque no correio/transferência eletrônica enviada, pagamento compensado, pagamento cancelado). Empregadores ou bolsas de seguros (insurance exchanges) podem usá-lo para informar aos pagadores sobre o pagamento de prêmios.

Pagadores e/ou prestadores podem ter a necessidade de informar prestadores e/ou reguladores sobre a situação da liquidação de reivindicações e da conclusão de pagamentos. Esse mesmo recurso pode ser usado por empregadores e bolsas de seguros para informar aos pagadores que os pagamentos de prêmios foram emitidos e liquidados.

O recurso PaymentNotice é um recurso de "evento" (event) do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

**Informações adicionais**

Informações adicionais sobre o conteúdo e o uso de avisos eletrônicos de pagamento podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.
- [Batches](https://hl7.org/fhir/R4/financial-module.html#batch) (lotes): como os eClaims podem tratar lotes de elegibilidade, reivindicações, pagamentos e respostas.

#### PaymentReconciliation

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/paymentreconciliation.html)

O recurso PaymentReconciliation fornece os detalhes de pagamento em lote associados a um pagamento feito pelo pagador de valores a receber, como os bens e serviços prestados por um prestador a pacientes cobertos por planos de seguro oferecidos por esse pagador. Estes são os detalhes de conciliação de pagamento, que podem corresponder, por exemplo, aos valores de pagamento individuais indicados em [ClaimResponses](https://hl7.org/fhir/R4/claimresponse.html) ou [Invoices](https://hl7.org/fhir/R4/invoice.html) específicos.

Os pagamentos em lote precisam fornecer um meio de associar os valores pagos referentes a Claims, Invoices e outras trocas e ajustes financeiros específicos ao próprio pagamento em lote, para conciliar as contas a receber.

O recurso PaymentReconciliation é um recurso de "evento" (event) do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

**Informações adicionais**

Informações adicionais sobre o conteúdo e o uso de avisos eletrônicos de pagamento podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.

### General (Geral)

#### Account

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/account.html)

O recurso Account funciona como um registro central no qual cobranças, pagamentos e ajustes são lançados. Ele contém informações sobre quais partes são responsáveis pelo pagamento da conta.

Embora a Account conceitualmente tenha um saldo, expressar esse saldo diretamente como uma propriedade do recurso é difícil, por causa da complexidade dos contratos de preços. Uma operação para recuperar o saldo atual de uma conta está em consideração como trabalho futuro.

#### ChargeItem

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/chargeitem.html)

Acompanhar informações financeiras é vital nos sistemas de administração de pacientes e de finanças da maioria das organizações de saúde. O recurso ChargeItem descreve a cobrança pelo fornecimento de produtos de um prestador de serviços de saúde a um determinado paciente, referindo-se portanto não apenas ao produto, mas contendo também detalhes do fornecimento, como data, hora, quantidades e as organizações e pessoas participantes. O uso principal do ChargeItem é viabilizar o processo de faturamento e a alocação interna de custos. Eles são criados assim que os produtos são planejados ou fornecidos; as referências a Encounters e/ou Accounts podem ser mantidas em uma etapa posterior do processo.

O alvo de ChargeItem.definition pode fornecer informações sobre o código de cobrança, como preços e regras de inclusão/exclusão, bem como fatores que se aplicam em certas condições. Em muitos casos, porém, essas informações podem ter sido obtidas de fontes fora do FHIR, dependendo do formato de distribuição do catálogo de códigos. O ChargeItem pressupõe que essas informações sejam conhecidas implicitamente pelos sistemas que se comunicam ou compartilhadas explicitamente por meio de ChargeItem.definition. Por isso, informações explícitas de preço não são compartilhadas dentro do recurso ChargeItem. Além disso, não se espera que os sistemas que lançam os ChargeItems apliquem as regras associadas aos códigos de cobrança, pois eles podem não conhecer todo o contexto do paciente/encontro para avaliar essas regras. É responsabilidade de um motor de faturamento reunir os ChargeItems no contexto de uma Account ou de um Encounter em um determinado momento (por exemplo, na alta do paciente) e avaliar as regras associadas, o que resulta em alguns ChargeItems serem marcados com o status "not billable" (não faturável), caso as regras os excluam do faturamento, ou em criar transações financeiras de acordo com o preço base e os fatores. As referências adicionais a Encounter/EpisodeOfCare, Patient/Group e serviços fornecem mais contexto para ajudar os sistemas de faturamento a determinar a conta adequada e estabelecer o contexto clínico/financeiro para avaliar as regras associadas aos códigos de cobrança.

#### ChargeItemDefinition

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/chargeitemdefinition.html)

O ChargeItemDefinition guarda todas as informações de faturamento relevantes referentes a um código de cobrança ou a um produto.

Muitos sistemas de faturamento têm regras associadas ao código, que podem definir se um código de cobrança é aplicável em um contexto específico ou se certos detalhes de faturamento (acréscimos, descontos) se aplicam. ChargeItemDefinitions também podem ser usados para guardar informações de preço referentes a apenas uma instância específica de um produto (por exemplo, Device, Medication ou Substance), o que pode ser um requisito para dispositivos ou medicamentos feitos sob medida, ou para outros produtos cujo preço varia por instância. As regras de aplicabilidade podem incluir:

- um código de cobrança só é aplicável em ambiente ambulatorial
- um acréscimo que só se aplica a serviços prestados fora do horário comercial
- um desconto que só se aplica a pacientes de até 14 anos
- um código de cobrança que só pode ser cobrado uma vez por Encounter
- um código de cobrança que só pode ser cobrado em combinação com outro código do mesmo sistema de faturamento

Um motor de faturamento aplica os ChargeItemDefinitions a todos os ChargeItems de uma Account específica para selecionar todos os itens faturáveis e obter os detalhes de preço para criar uma Invoice. No entanto, ChargeItems podem ser validados em relação a um ChargeItemDefinition a qualquer momento, usando a operação $apply.

#### Contract

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/contract.html)

Este recurso permite a instanciação de vários tipos de acordos ou políticas juridicamente exequíveis como artefatos compartilháveis, consumíveis e executáveis, bem como de conteúdo precursor no qual as instâncias podem se basear, ou de artefatos derivados que apoiam a gestão da sua instância de base. O recurso é geral o suficiente para codificar uma ampla gama de artefatos jurídicos, como:

- uma instância de Contract, que pode passar por transições de estado jurídico durante a sua formação.
- modelos (templates) de regras, obrigações e proibições, ou instâncias acordadas delas.
- uma política organizacional ou jurisdicional, por exemplo, para estabelecer regras de conduta ou obrigações necessárias para alcançar bens sociais. Ou pode codificar uma instância de contrato, que pode ser aceita por uma parte em troca das contrapartidas oferecidas por outra parte.
- um derivado de uma instância de contrato para fins de gestão do fluxo de trabalho do acordo, por exemplo, para a recuperação ou indicação de termos acordados, como as entidades autorizadas a trocar os ativos regidos.

Contratos são promessas ou entendimentos exequíveis por lei em caso de qualquer violação ou quebra por qualquer parte ou organização envolvida. Uma instância de Contract pode ser um mandato unilateral, como uma política, ou um acordo unilateral, bilateral ou multilateral, o que afeta a influência das partes sobre os termos do acordo e os ônus e riscos assumidos.

O recurso Contract pode ser tipado para dar suporte a vários tipos de políticas de domínio e acordos contratuais, e a especializações desses tipos.

Uma instância de Contract deve incluir pelo menos um termo com uma oferta, que obriga o ofertante a fazer ou não fazer, realizar ou efetivar alguma ação em troca de alguma contrapartida do destinatário da oferta, por exemplo, outra ação ou omissão obrigatória, ou um ativo.

O elemento action do Contract segue o padrão Request para descrever a proposta, o plano ou a ordem de efetivar o serviço ou a atividade obrigatória especificada na oferta de um termo. O action do Contract pode referenciar e especificar os papéis de uma ou mais entidades-alvo, dos solicitantes e dos executores. Ao seguir o padrão Request, o Contract fornece os critérios necessários para avaliar se as obrigações contratuais foram cumpridas, por exemplo, no caso de uma política de privacidade, por um sistema de controle de acesso.

O elemento asset do Contract permite a descrição detalhada da contrapartida trocada em uma instância de Contract, ou do cumprimento de um imperativo de política, como a obrigação de prestar socorro exigida pela lei local.

O elemento valuedItem do Contract permite a descrição detalhada do valor monetário de um ativo do Contract que está sendo comercializado, do preço dos produtos vendidos ou dos impostos sobre a propriedade exigidos por uma lei tributária jurisdicional.

Um Contract pode ser usado como um derivado de conteúdo, que contém o conteúdo mínimo derivado da fonte de informação de base em uma etapa específica do seu ciclo de vida, necessário para a gestão e as comunicações sobre essa fonte de informação de base. Por exemplo, os metadados usados para registrar as características de um Contract e o endereço de recuperação em um ecossistema federado de troca de registry/repository.

Além de outros usos de derivados, o recurso Contract pode funcionar simplesmente como a representação computável do contrato executado (assinado), que pode estar anexado ao recurso Contract como o anexo do contrato em papel digitalizado "juridicamente vinculante" ou como um local referenciado, ou como o formulário eletrônico "amigável", como uma página html ou um QuestionnaireResponse.

Usando os elementos linkID do Contract, que estão associados aos elementos-chave do Contract, um recurso Contract pode ser preenchido automaticamente com os valores expressos em um QuestionnaireResponse relacionado.

Observe que o recurso Contract só pode ser considerado o contrato juridicamente vinculante se a intenção for que ele seja a única codificação "executada" desse contrato e se incluir as assinaturas juridicamente vinculantes. Ou seja, mesmo que o recurso Contract seja preenchido com base no conteúdo de um contrato em papel ou de um formulário eletrônico de contrato destinado a coletar tanto o conteúdo quanto a assinatura das partes relevantes, se as partes contratantes tiverem acordado ou reconhecido que o recurso Contract transmite o contrato jurídico vinculante e exequível e que ele é totalmente rastreável aos formulários usados para coletar o seu conteúdo, atendendo ao conceito jurídico de estar "dentro dos quatro cantos do contrato" — isto é, que o significado do contrato, testamento ou escritura é representado exclusivamente por esta instância do recurso Contract. Esse uso poderia ser implementado com tecnologia de livro-razão digital (digital ledger) para formar um "contrato inteligente" (smart contract), na medida em que uma instância dê suporte aos elementos essenciais para algoritmos computáveis destinados a produzir algum resultado.

> Nota da tradução: a frase longa que começa com "Ou seja, mesmo que..." está gramaticalmente incompleta no original (a condição "se as partes contratantes tiverem acordado..." não tem a oração principal); a tradução mantém a mesma estrutura.

Quando o recurso Consent se aplicar, deve ser usado o recurso Consent. Quando existir um Contract para uma diretiva de consentimento e também existir um Consent para isso, o Consent deve referenciar o Contract.

#### ExplanationOfBenefit

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/explanationofbenefit.html)

O recurso ExplanationOfBenefit (EOB — explicação de benefícios) combina informações-chave de um Claim, de um ClaimResponse e, opcionalmente, de uma Account, para informar ao paciente os bens e serviços prestados por um prestador e a liquidação feita pela cobertura do paciente em relação a esse Claim. O recurso ExplanationOfBenefit também pode ser usado como recurso de troca de dados para análise de dados em massa, já que abrange informações de Claim, ClaimResponse e Coverage/elegibilidade.

É a combinação lógica do Claim, do ClaimResponse e de algumas informações contábeis da Coverage referentes a um único pagador, preparada para ser consumida pelo titular e/ou pelo paciente. Não é simplesmente uma série de ponteiros para os modelos de conteúdo referenciados; é um subconjunto físico, com escopo na análise feita por um único pagador, que detalha os serviços prestados, os valores a liquidar e a quem, e, opcionalmente, a cobertura permitida pela apólice e os valores usados até a data.

Normalmente, o EOB só é usado para transmitir as informações do Claim (use=claim) e do ClaimResponse associado a pacientes ou titulares. Também pode ser usado para transmitir informações consolidadas de solicitação e resposta de pré-determinação e autorização prévia a pacientes ou titulares. Um EOB nunca será criado para troca de informações com o paciente ou titular se tiver sido detectado um erro no Claim.

Também se reconhece que "EOB" é um termo que carrega significados adicionais em certas áreas do setor. Quando o recurso estava sendo desenvolvido originalmente, houve uma discussão considerável sobre adotar um nome alternativo para o recurso, mas, depois de muita discussão, decidiu-se que o nome ExplanationOfBenefit tem a vantagem da familiaridade, comprovada pela adoção inicial do recurso para vários propósitos.

**Nota:** ao criar perfis de EOB para troca de informações focada no paciente, os detalhes de pagamento, exceto a data, devem ser excluídos se o beneficiário do pagamento (payee) for o prestador, pois isso vazaria informações comerciais confidenciais.

**Nota:** o EOB **NÃO DEVE (SHALL NOT)** ser usado como substituto de um ClaimResponse ao responder a Claims. Somente o ClaimResponse contém as informações de análise adequadas para a resposta de um pagador a um Claim.

O recurso ExplanationOfBenefit é um recurso de "evento" (event) do ponto de vista do workflow do FHIR — veja [Workflow Event](https://hl7.org/fhir/R4/workflow.html#event).

**Informações adicionais**

Informações adicionais sobre o conteúdo e o uso de reivindicações eletrônicas podem ser encontradas em:

- [Financial Resource Status Lifecycle](https://hl7.org/fhir/R4/financial-module.html#resource-status): como o .status é usado nos recursos financeiros.
- [Secondary Use of Resources](https://hl7.org/fhir/R4/financial-module.html#secondary-use) (uso secundário de recursos): como recursos como Claim e ExplanationOfBenefit podem ser usados para relatórios e troca de dados para análise, e não apenas para a troca de eClaims entre prestadores e pagadores.
- [Subrogation](https://hl7.org/fhir/R4/financial-module.html#subrogation) (sub-rogação): como os eClaims podem tratar as coberturas de seguro do paciente quando outra seguradora, e não o prestador, vai liquidar a reivindicação e potencialmente recuperar custos junto às coberturas especificadas.
- [Coordination of Benefit](https://hl7.org/fhir/R4/financial-module.html#cob) (coordenação de benefícios): como os eClaims podem tratar várias coberturas de seguro do paciente.
- [RealTime Exchange and Obtaining EOBs](https://hl7.org/fhir/R4/financial-module.html#real-time) (troca em tempo real e obtenção de EOBs): EOBs podem ser obtidos por polling (consulta periódica) ou por REST do FHIR (SEARCH).
- [Attachments and Supporting Information](https://hl7.org/fhir/R4/financial-module.html#attachments) (anexos e informações de apoio): como os eClaims podem tratar o fornecimento de informações de apoio, seja por conteúdo ou por referência, dentro do recurso eClaim quando enviado ao pagador, ou mais tarde em um recurso que se refere ao recurso eClaim em questão. Isso também inclui como os pagadores podem solicitar informações de apoio adicionais aos prestadores.

#### InsurancePlan

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/insuranceplan.html)

Um produto é um pacote distinto de benefícios de cobertura de seguro saúde oferecido sob um determinado tipo de rede. Os produtos de um pagador normalmente diferem por tipo de rede e/ou por benefícios de cobertura. Um plano combina os benefícios de cobertura de seguro saúde de um produto com a estrutura específica de compartilhamento de custos oferecida a um consumidor. Um produto pode compreender vários planos.

O InsurancePlan descreve uma oferta de seguro saúde composta por uma lista de benefícios cobertos (isto é, o produto), os custos associados a esses benefícios (isto é, o plano) e informações adicionais sobre a oferta, como quem é o dono e quem a administra, uma área de cobertura, informações de contato etc.

---

## Specialized (Especializados)

### Public Health & Research (Saúde pública e pesquisa)

#### ResearchStudy

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/researchstudy.html)

Este recurso é um [*recurso de definição*](https://hl7.org/fhir/R4/workflow.html#definition) do ponto de vista do workflow do FHIR — veja [Workflow](https://hl7.org/fhir/R4/workflow.html).

Um estudo de pesquisa é uma forma científica de melhorar ou desenvolver novos métodos de cuidado à saúde. Os estudos são desenhados para responder a perguntas específicas sobre como prevenir, diagnosticar ou tratar doenças e distúrbios. O recurso ResearchStudy descreve informações essenciais sobre o estudo, incluindo o propósito, o objetivo, o patrocinador, o investigador, a terapia, a condição estudada, o cronograma de atividades e outros itens-chave.

Usos do recurso ResearchStudy incluem:

- registrar um ensaio clínico em um registro de ensaios, como o clinicaltrials.gov
- comunicar informações do protocolo do estudo entre as partes interessadas do estudo
- apoiar a configuração do estudo nos centros e nos formulários
- agrupar recursos Observation por estudo
- montar um cronograma de atividades (Schedule of Activities) para o estudo e seus sujeitos

Este recurso é referenciado por [UsageContext](https://hl7.org/fhir/R4/metadatatypes.html#UsageContext), [AdverseEvent](https://hl7.org/fhir/R4/adverseevent.html#AdverseEvent), [MedicinalProduct](https://hl7.org/fhir/R4/medicinalproduct.html#MedicinalProduct), por ele mesmo e por [ResearchSubject](https://hl7.org/fhir/R4/researchsubject.html#ResearchSubject).

#### ResearchSubject

**Maturidade:** 1 · [Página R4](https://hl7.org/fhir/R4/researchsubject.html)

Um sujeito de pesquisa é a entidade de interesse em um estudo de pesquisa, normalmente um ser humano ou um animal, mas também pode ser um dispositivo, um grupo de humanos ou animais, ou uma amostra de tecido. O recurso ResearchSubject descreve informações essenciais sobre o sujeito, incluindo o gênero, a data de nascimento, o estudo, o braço do estudo, o status do consentimento e outros itens-chave. Sujeitos humanos de pesquisa normalmente não são rastreáveis até uma pessoa específica, para proteger a privacidade do sujeito.

O recurso ResearchSubject é usado nas seguintes atividades de pesquisa:

- consentimento e inscrição em um estudo de pesquisa
- exposição à terapia em teste
- avaliação dos resultados da terapia em teste
- notificação de eventos adversos

### Definitional Artifacts (Artefatos de definição)

#### ActivityDefinition

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/activitydefinition.html)

**Este recurso é um recurso de *definição* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Definition](https://hl7.org/fhir/R4/workflow.html#definition).

Um ActivityDefinition é uma descrição compartilhável e consumível de alguma atividade a ser realizada. Ele pode ser usado para especificar ações a serem tomadas como parte de um fluxo de trabalho, de um conjunto de pedidos (order set) ou de um protocolo, ou pode ser usado de forma independente como parte de um catálogo de atividades, como itens que podem ser pedidos (orderables).

Para mais informações sobre como as definições de atividade podem ser usadas para construir recursos de solicitação, veja o tópico Applying an ActivityDefinition abaixo (na página original).

#### DeviceDefinition

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/devicedefinition.html)

O recurso DeviceDefinition é usado para descrever as características e as capacidades de um dispositivo médico.

#### EventDefinition

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/eventdefinition.html)

**Este recurso é um recurso de *definição* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Definition](https://hl7.org/fhir/R4/workflow.html#definition).

O EventDefinition fornece uma descrição reutilizável de um evento. O recurso dá suporte à descrição de diferentes tipos de eventos, incluindo eventos nomeados, eventos periódicos e eventos baseados em dados. Para cada um deles, o recurso também dá suporte a uma descrição formal do evento. Por exemplo, um evento "monitor-emergency-admissions" (monitorar internações de emergência) pode ser um evento nomeado, mas também fornecer uma descrição formal do evento como o monitoramento de encontros que ocorrem em locais do departamento de emergência.

#### ObservationDefinition

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/observationdefinition.html)

**Observe que este conteúdo é preliminar e não passou pela revisão adequada dos grupos de trabalho competentes.**

Uma instância de ObservationDefinition representa os aspectos de definição de um tipo de observação. Este recurso é usado em um catálogo de produtos ou serviços de saúde. Ele fornece a definição de observações que são usadas como entrada ou produzidas como resultado desses produtos e serviços. O foco dos aspectos de definição do ObservationDefinition não está na ação de realizar observações daquele tipo, mas sim no resultado das observações. Uma instância de ObservationDefinition representa um conjunto de restrições aplicáveis ao valor produzido por observações desse tipo. Esse conjunto de restrições pode ter duas utilidades: 1) orientar o registro do resultado de uma observação do tipo definido; 2) ajudar quem consome os resultados de observações desse tipo a interpretar corretamente esses resultados.

Por exemplo, em um catálogo de serviços laboratoriais de diagnóstico in vitro, os recursos ObservationDefinition descrevem as observações que devem ser fornecidas por quem faz o pedido junto com um serviço pedido (perguntas feitas no momento do pedido ou da coleta da amostra, resultados anteriores), bem como as observações que serão reportadas depois que o serviço for realizado.

Em um catálogo de medicamentos, recursos ObservationDefinition podem ser usados para descrever observações cujo resultado precisa ser verificado em relação à prescrição de um determinado produto medicinal (faixa terapêutica, unidades ...).

No catálogo de testes de um dispositivo de diagnóstico in vitro, recursos ObservationDefinition podem ser usados para caracterizar (faixa absoluta, unidade, precisão decimal, valores críticos ...) as observações que serão produzidas pelos testes IVD realizados pelo dispositivo.

O ObservationDefinition pode ser usado para caracterizar observações de qualquer disciplina.

#### PlanDefinition

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/plandefinition.html)

**Este recurso é um recurso de *definição* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Definition](https://hl7.org/fhir/R4/workflow.html#definition).

Uma plan definition (definição de plano) é um grupo predefinido de ações a serem tomadas em circunstâncias específicas, muitas vezes incluindo elementos condicionais, opções e outros pontos de decisão. O recurso é flexível o suficiente para representar uma variedade de fluxos de trabalho, bem como ativos de suporte à decisão clínica e de melhoria da qualidade, incluindo conjuntos de pedidos (order sets), protocolos e regras de suporte à decisão.

PlanDefinitions podem conter grupos hierárquicos de definições de ação, em que cada definição de ação descreve uma atividade a ser realizada (muitas vezes em termos de um recurso [ActivityDefinition](https://hl7.org/fhir/R4/activitydefinition.html)), e cada grupo define comportamentos adicionais, relações e condições aplicáveis entre as ações da definição como um todo.

Além de descrever o que deve acontecer, cada ação em uma plan definition pode especificar *quando* e *se* a ação deve acontecer. Para quando a ação deve ser tomada, o elemento `trigger` especifica que a ação deve ser tomada em resposta à ocorrência de algum gatilho (como chegar a um determinado ponto de um fluxo de trabalho, ou como resultado de uma prescrição ser feita). Para se a ação deve ser tomada, o elemento `condition` pode ser usado para fornecer uma expressão que avalia como verdadeiro ou falso, indicando se a ação se aplica ao contexto específico.

O processo de aplicar um PlanDefinition a um contexto específico normalmente produz recursos de solicitação que representam as ações que devem ser realizadas, normalmente agrupados em um [CarePlan](https://hl7.org/fhir/R4/careplan.html) e/ou em um [RequestGroup](https://hl7.org/fhir/R4/requestgroup.html) para registrar as relações entre os recursos de solicitação resultantes.

Cada ActivityDefinition é usado para construir um recurso específico, com base na definição da atividade combinada com informações de contexto do paciente específico ao qual a plan definition está sendo aplicada.

Assim como no ActivityDefinition, um PlanDefinition pode fornecer informações sobre como transformar a atividade em um recurso de intenção específico, seja especificando um [StructureMap](https://hl7.org/fhir/R4/structuremap.html) que possa ser usado para fazer a transformação completa, seja especificando valores para elementos específicos do recurso resultante, usando elementos `dynamicValue` na ação.

Observe que esses mecanismos são oferecidos tanto no ActivityDefinition quanto no PlanDefinition para permitir descrições de transformação reutilizáveis, bem como a personalização dessas descrições em contextos específicos. Assim, as descrições de transformação especificadas no PlanDefinition *sobrepõem* (override) as descrições de transformação definidas no ActivityDefinition.

Valores dinâmicos dentro das definições podem ser fornecidos especificando a expressão diretamente, ou referenciando uma expressão definida em uma biblioteca (library). Para mais informações sobre como referenciar expressões dentro de recursos, consulte o tópico [Using Expressions](https://hl7.org/fhir/R4/clinicalreasoning-topics-using-expressions.html).

Como exemplo, o conjunto de pedidos de exemplo Low Suicide Risk (baixo risco de suicídio), da Clinical Decision Support Knowledge Artifact Specification, pode ser representado usando as estruturas PlanDefinition e ActivityDefinition: [Low Suicide Risk Example Order Set](https://hl7.org/fhir/R4/plandefinition-example.html).

Além da representação de PlanDefinitions, a operação [$apply](https://hl7.org/fhir/R4/plandefinition-operation-apply.html) permite que PlanDefinitions sejam aplicados a um contexto específico, como um paciente, um profissional ou uma instituição. Especificamente para conjuntos de pedidos (order sets), espera-se que essa operação faça os pedidos definidos pelo conjunto de pedidos, de forma consistente com os requisitos funcionais de serviço definidos pela [Order Set specification](http://www.hl7.org/implement/standards/product_brief.cfm?product_id=287).

#### Questionnaire

**Maturidade:** 3 · [Página R4](https://hl7.org/fhir/R4/questionnaire.html)

Um **Questionnaire** (questionário) é uma coleção organizada de perguntas destinada a obter informações de pacientes, prestadores ou outros indivíduos envolvidos no domínio da saúde. Pode ser uma lista simples e plana de perguntas ou pode ser organizado hierarquicamente em grupos e subgrupos, cada um contendo perguntas. O **Questionnaire** define as perguntas a serem feitas, como elas são ordenadas e agrupadas, qualquer texto instrutivo intercalado e quais são as restrições sobre as respostas permitidas. Os resultados de um **Questionnaire** podem ser comunicados usando o recurso [QuestionnaireResponse](https://hl7.org/fhir/R4/questionnaireresponse.html).

Os questionários atendem à necessidade de comunicar dados originados de formulários usados em exames de história clínica, questionários de pesquisa e, às vezes, registros completos de especialidades clínicas. Em muitos sistemas, esses dados são coletados usando telas e formulários definidos pelo usuário. Os questionários definem detalhes da coleta de dados — exatamente quais perguntas foram feitas, em que ordem, quais eram as opções de resposta etc. Cada uma dessas perguntas faz parte do Questionnaire e, como tal, o Questionnaire é um recurso identificável separadamente, enquanto as perguntas individuais não são. (As perguntas do Questionnaire podem ser vinculadas a elementos de dados compartilhados usando o elemento `Questionnaire.item.definition`.)

Exemplos de questionários incluem:

- história médica pregressa (PMH)
- doenças na família
- história social
- questionários de pesquisa / formulários de pesquisa clínica (CRFs)
- formulários de qualidade e avaliação
- formulário de admissão do paciente (por exemplo, na prancheta)
- formulários de apoio a pedidos de reembolso ao seguro

Este recurso tem escopo limitado a dar suporte às características de questionários simples. No entanto, foram definidas extensões comuns para permitir comportamentos mais sofisticados. Isso inclui:

- [Questionnaire core extensions](https://hl7.org/fhir/R4/questionnaire-extensions.html), que define as características descritivas adicionais dos questionários e de seus grupos e perguntas
- [Element extensions](https://hl7.org/fhir/R4/element-extensions.html), que podem descrever restrições adicionais sobre as respostas permitidas nos questionários, como o tamanho de strings e faixas de datas e números

Guias de implementação adicionais, em particular o IG Structured Data Capture (SDC) Questionnaire, fornecem orientações, extensões e operações que dão suporte a capacidades adicionais e permitem definir questionários mais sofisticados e suas respostas correspondentes.

#### SpecimenDefinition

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/specimendefinition.html)

O SpecimenDefinition define um tipo de amostra, que pode ser associado a procedimentos de diagnóstico in vitro descritos em um catálogo de serviços que podem ser pedidos. O SpecimenDefinition descreve o tipo de amostra a ser coletada do sujeito desses procedimentos, bem como os requisitos que se aplicam à atividade de coleta e ao preparo do sujeito para essa coleta. Este recurso também descreve o(s) tipo(s) associado(s) de amostra acondicionada para teste, que são o resultado da atividade de coleta da amostra. Uma amostra acondicionada para teste é descrita pelo(s) tipo(s) de recipiente e pelo possível aditivo a ser usado, pelos volumes mínimo e normal de coleta e pelas condições de armazenamento, transporte e manuseio da amostra depois de coletada e acondicionada. Este recurso é um componente necessário de um catálogo compartilhável de serviços de diagnóstico in vitro que podem ser pedidos. Os sujeitos desses serviços podem ser pacientes humanos, sujeitos vivos não humanos ou materiais não vivos, como água, superfícies, dispositivos médicos etc. Estão envolvidas todas as subespecialidades dos laboratórios de patologia clínica e anatômica, bem como todos os serviços de cuidado propensos a pedir serviços de diagnóstico in vitro a esses laboratórios. Um catálogo de serviços que podem ser pedidos geralmente pertence a um laboratório ou instituição específicos. Mesmo assim, os itens de dados usados para construir esse catálogo têm significado e interesse universais.

### Evidence-Based Medicine (Medicina baseada em evidências)

#### ResearchDefinition

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/researchdefinition.html)

**Este recurso é um recurso de *definição* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Definition](https://hl7.org/fhir/R4/workflow.html#definition).

"TODO" (a fazer). A especificação R4 não traz outro texto para esta seção.

#### ResearchElementDefinition

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/researchelementdefinition.html)

**Este recurso é um recurso de *definição* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Definition](https://hl7.org/fhir/R4/workflow.html#definition).

"TODO" (a fazer). A especificação R4 não traz outro texto para esta seção.

#### Evidence

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/evidence.html)

O escopo do recurso Evidence é descrever o estado condicional (a população e as exposições consideradas ou comparadas dentro de uma população), com ou sem os desfechos, sobre o qual trata um conhecimento (evidência, asserção, recomendação). O recurso Evidence é uma série, comumente agrupada, de variáveis de evidência da especificação "PICO" do conhecimento médico:

- **Population** (população) — a população dentro da qual exposições e desfechos estão sendo considerados
- **Intervention** (intervenção) — o estado condicional ou o estado de exposição descrito, para o qual se expressa o risco de um desfecho ou o efeito sobre ele
- **Comparison** (comparação) — o estado condicional alternativo ou o estado de exposição alternativo, quando se comparam estados quanto ao efeito sobre um desfecho
- **Outcome** (desfecho) — o resultado ou efeito de uma intervenção ou exposição em uma população

PICO (e suas variantes, como PECO ou PICOT) é um acrônimo universal usado nas comunidades de medicina baseada em evidências para expressar com clareza perguntas de pesquisa e achados de evidências. O recurso Evidence permite expressar o conceito de ordem superior para recomendações em saúde em que vários desfechos são considerados, e o conceito/combinação de ordem superior para formular perguntas de pesquisa.

#### EvidenceVariable

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/evidencevariable.html)

**Este recurso é um recurso de *definição* do ponto de vista do workflow do FHIR** — veja [Workflow](https://hl7.org/fhir/R4/workflow.html), especificamente [Definition](https://hl7.org/fhir/R4/workflow.html#definition).

O escopo do recurso EvidenceVariable é descrever um elemento "PICO" sobre o qual trata um conhecimento (evidência, asserção, recomendação). PICO significa:

- **Population** (população) — a população dentro da qual exposições e desfechos estão sendo considerados
- **Intervention** (intervenção) — o estado condicional ou o estado de exposição descrito, para o qual se expressa o risco de um desfecho ou o efeito sobre ele
- **Comparison** (comparação) — o estado condicional alternativo ou o estado de exposição alternativo, quando se comparam estados quanto ao efeito sobre um desfecho
- **Outcome** (desfecho) — o resultado ou efeito de uma intervenção ou exposição em uma população

PICO (e suas variantes, como PECO ou PICOT) é um acrônimo universal usado nas comunidades de medicina baseada em evidências para expressar com clareza perguntas de pesquisa e achados de evidências. O recurso EvidenceVariable permite expressar os componentes de uma pergunta PICO em formatos codificáveis e reutilizáveis.

#### EffectEvidenceSynthesis

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/effectevidencesynthesis.html)

O escopo do recurso EffectEvidenceSynthesis é descrever as estimativas do efeito de uma exposição sobre um desfecho, quando as estimativas de efeito são derivadas da combinação de estudos de pesquisa. As estimativas de efeito são uma medida da diferença entre o estado de exposição e um estado de exposição alternativo (muitas vezes chamado de estado controle ou comparador). A expressão de estimativas de efeito é feita em toda a comunicação de pesquisas biomédicas, em revisões sistemáticas e em referências clínicas de todas as disciplinas.

#### RiskEvidenceSynthesis

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/riskevidencesynthesis.html)

O escopo do recurso RiskEvidenceSynthesis é descrever a probabilidade de um desfecho em uma população com uma exposição, quando a estimativa de risco é derivada da combinação de estudos de pesquisa. Estimativas de risco não são efeitos e não representam uma diferença entre estados de exposição. A expressão de estimativas de risco é feita em toda a comunicação de pesquisas biomédicas, em revisões sistemáticas e em referências clínicas de todas as disciplinas. Estimativas de risco como "síntese" de estudos de pesquisa são um conceito de estimação de risco diferente das estimativas de risco para uma pessoa individual.

### Quality Reporting & Testing (Relatórios de qualidade e testes)

#### Measure

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/measure.html)

O recurso Measure representa uma definição estruturada e computável de uma medida relacionada à saúde, como uma medida de qualidade clínica, um indicador de saúde pública ou uma medida de análise populacional. Uma medida de qualidade é uma ferramenta quantitativa para avaliar o desempenho de um indivíduo ou organização em relação a um processo ou desfecho especificado, por meio da medição de ações, processos ou desfechos do cuidado clínico. As medidas de qualidade muitas vezes são derivadas de diretrizes clínicas e são desenhadas para determinar se o cuidado adequado foi prestado, dado um conjunto de critérios clínicos e uma base de evidências.

Observe que o próprio Measure normalmente não contém nenhuma lógica; em vez disso, é referenciado um recurso [Library](https://hl7.org/fhir/R4/library.html) que contém a lógica exigida pela medida, e os vários elementos de expressão, como os critérios de população, referenciam expressões nomeadas dentro dessa biblioteca (ou bibliotecas). Além disso, se o Measure referenciar várias bibliotecas, então quaisquer referências a expressões dentro do recurso devem ser qualificadas com o nome da biblioteca que contém a expressão referenciada.

Para uma discussão detalhada de como usar os recursos Measure e MeasureReport, consulte o tópico [Quality Reporting](https://hl7.org/fhir/R4/clinicalreasoning-quality-reporting.html).

#### MeasureReport

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/measurereport.html)

O recurso MeasureReport representa os resultados do cálculo de uma medida para um sujeito específico ou para um grupo de sujeitos. A operação `$evaluate-measure` do recurso [Measure](https://hl7.org/fhir/R4/measure.html) é definida para retornar um MeasureReport. O recurso é capaz de representar três níveis diferentes de relatório: individual, lista de sujeitos (subject-list) e resumo (summary).

O recurso se baseia em requisitos do HL7 CDA R2 Implementation Guide: Quality Reporting Document Architecture - Category 1 (QRDA I) DSTU Release 3 (US Realm) e dos guias de implementação HL7 Implementation Guide for CDA Release 2: Quality Reporting Document Architecture - Category III (QRDA III), DSTU Release 1.

Para uma discussão detalhada de como usar os recursos Measure e MeasureReport, consulte o tópico [Quality Reporting](https://hl7.org/fhir/R4/clinicalreasoning-quality-reporting.html).

Observe que este recurso é um caso especial da noção mais geral de resultado de avaliação de uma consulta. No entanto, como o caso geral exige a capacidade de representar conteúdo arbitrário, este recurso usa uma estrutura simples de indicadores para descrever o tamanho de cada tipo de população definido na medida. A intenção é poder representar também o caso mais geral, seja generalizando este recurso, seja tornando esta estrutura um perfil de um recurso mais geral, e estamos buscando ativamente comentários sobre quais abordagens podem ser adotadas para atingir esse objetivo.

#### TestScript

**Maturidade:** 2 · [Página R4](https://hl7.org/fhir/R4/testscript.html)

O recurso TestScript é usado para definir testes que podem ser executados em um ou mais servidores FHIR. O recurso TestScript normalmente contém:

- uma lista de fixtures (recursos necessários usados nos testes)
- procedimentos de preparação (setup)
- um conjunto de testes relacionados por tema
- procedimentos de limpeza (teardown)

Por exemplo, um TestScript pode trazer um conjunto de testes focados na busca de Patients e na validação das respostas em Bundle. As fixtures desse teste conteriam uma lista de recursos Patient necessários para que o teste seja concluído com sucesso. Os procedimentos de preparação criam as fixtures no servidor FHIR sendo testado. Uma série de testes executa vários parâmetros de busca e procura as fixtures nos resultados. Os procedimentos de limpeza então removem (excluem) do servidor FHIR as fixtures criadas durante a preparação.

O propósito do TestScript é codificar, em uma representação executável, testes que possam ser usados para:

1. determinar se um determinado servidor FHIR segue a especificação FHIR, e
2. determinar se dois ou mais servidores FHIR implementam capacidades de forma compatível ou interoperável.

Pode não ser possível automatizar totalmente o segundo objetivo (especialmente no que diz respeito a regras de negócio que podem estar por cima de implementações diferentes); no entanto, os testes devem ser capazes de determinar se dois servidores dão suporte às operações, value sets, perfis e extensões para trocar Bundles de recursos (como os retornados pela [operação Patient $everything](https://hl7.org/fhir/R4/operation-patient-everything.html)).

#### TestReport

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/testreport.html)

O recurso [TestScript](https://hl7.org/fhir/R4/testscript.html) é usado para definir testes que podem ser executados em um ou mais servidores FHIR. O recurso TestReport define como os sistemas devem codificar os resultados resumidos da execução de um TestScript.

A estrutura do TestReport espelha os conceitos do TestScript de ter seções para setup (preparação), tests (testes) e teardown (limpeza). Se presentes, essas listas ordenadas devem espelhar as ações (operações ou asserções) do TestScript referenciado, com um código de resultado: pass, skip, fail, warning ou error.

### Medication Definition (Definição de medicamentos)

#### MedicinalProduct

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproduct.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

Qualquer produto farmacêutico, ou combinação de produtos farmacêuticos, que possa ser administrado a seres humanos (ou animais) para tratar ou prevenir doenças, com o objetivo/propósito de fazer um diagnóstico médico ou de restaurar, corrigir ou modificar funções fisiológicas.

Um produto medicinal pode conter na embalagem um ou mais itens fabricados e um ou mais produtos farmacêuticos. Em certas regiões, um produto medicinal também pode ser definido como qualquer substância ou combinação de substâncias que possa ser usada para fazer um diagnóstico médico.

Isso se aplica a produtos medicinais proprietários para uso humano, destinados a ser colocados no mercado, e a produtos medicinais fabricados industrialmente, cuja comercialização foi autorizada por uma agência reguladora de medicamentos. No entanto, as disposições não se aplicam a: i) produtos medicinais preparados conforme prescrição (por exemplo, preparados em uma farmácia a partir de uma prescrição destinada a um paciente específico); ii) produtos medicinais preparados de acordo com uma fórmula oficial (por exemplo, preparados em uma farmácia de acordo com as instruções de uma farmacopeia e destinados a ser entregues diretamente ao paciente pela farmácia); iii) produtos medicinais destinados a ensaios de pesquisa e desenvolvimento (veja 11.2 Investigational Medicinal Product); e iv) produtos intermediários destinados a processamento posterior por um fabricante autorizado. [de ENV 13607 e ENV 12610]

Este recurso é referenciado por [MedicinalProductAuthorization](https://hl7.org/fhir/R4/medicinalproductauthorization.html#MedicinalProductAuthorization), [MedicinalProductContraindication](https://hl7.org/fhir/R4/medicinalproductcontraindication.html#MedicinalProductContraindication), [MedicinalProductIndication](https://hl7.org/fhir/R4/medicinalproductindication.html#MedicinalProductIndication), [MedicinalProductInteraction](https://hl7.org/fhir/R4/medicinalproductinteraction.html#MedicinalProductInteraction), [MedicinalProductPackaged](https://hl7.org/fhir/R4/medicinalproductpackaged.html#MedicinalProductPackaged) e [MedicinalProductUndesirableEffect](https://hl7.org/fhir/R4/medicinalproductundesirableeffect.html#MedicinalProductUndesirableEffect).

#### MedicinalProductAuthorization

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductauthorization.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

MedicinalProductAuthorization é um recurso que abrange a autorização de comercialização (registro) de um produto medicinal, do ponto de vista regulatório.

Este recurso é referenciado por [MedicinalProductPackaged](https://hl7.org/fhir/R4/medicinalproductpackaged.html#MedicinalProductPackaged).

#### MedicinalProductContraindication

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductcontraindication.html)

Um motivo pelo qual um produto medicinal não deve ser usado em um determinado contexto.

#### MedicinalProductIndication

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductindication.html)

Uma situação médica em que é apropriado usar um produto medicinal.

Este recurso é referenciado por [MedicinalProduct](https://hl7.org/fhir/R4/medicinalproduct.html#MedicinalProduct) e [MedicinalProductContraindication](https://hl7.org/fhir/R4/medicinalproductcontraindication.html#MedicinalProductContraindication).

#### MedicinalProductIngredient

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductingredient.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

Material usado na preparação de um produto medicinal/farmacêutico.

O ingrediente faz parte de um produto medicinal, sozinho ou em combinação com outros ingredientes. O ingrediente também é um componente de um produto farmacêutico. O ingrediente é igual a uma substância com a indicação do papel específico que ela desempenha no produto.

Este recurso é referenciado por [MedicinalProductManufactured](https://hl7.org/fhir/R4/medicinalproductmanufactured.html#MedicinalProductManufactured) e [MedicinalProductPharmaceutical](https://hl7.org/fhir/R4/medicinalproductpharmaceutical.html#MedicinalProductPharmaceutical).

#### MedicinalProductInteraction

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductinteraction.html)

Para detalhar interações potenciais associadas ao uso de um produto medicinal.

#### MedicinalProductManufactured

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductmanufactured.html)

Qualquer produto farmacêutico, ou combinação de produtos farmacêuticos, que possa ser administrado a seres humanos (ou animais) para tratar ou prevenir doenças, com o objetivo/propósito de fazer um diagnóstico médico ou de restaurar, corrigir ou modificar funções fisiológicas.

Um produto medicinal pode conter na embalagem um ou mais itens fabricados e um ou mais produtos farmacêuticos. Em certas regiões, um produto medicinal também pode ser definido como qualquer substância ou combinação de substâncias que possa ser usada para fazer um diagnóstico médico.

Isso se aplica a produtos medicinais proprietários para uso humano, destinados a ser colocados no mercado, e a produtos medicinais fabricados industrialmente, cuja comercialização foi autorizada por uma agência reguladora de medicamentos. No entanto, as disposições não se aplicam a: i) produtos medicinais preparados conforme prescrição (por exemplo, preparados em uma farmácia a partir de uma prescrição destinada a um paciente específico); ii) produtos medicinais preparados de acordo com uma fórmula oficial (por exemplo, preparados em uma farmácia de acordo com as instruções de uma farmacopeia e destinados a ser entregues diretamente ao paciente pela farmácia); iii) produtos medicinais destinados a ensaios de pesquisa e desenvolvimento (veja 11.2 Investigational Medicinal Product); e iv) produtos intermediários destinados a processamento posterior por um fabricante autorizado. [de ENV 13607 e ENV 12610]

Este recurso é referenciado por [MedicinalProductPackaged](https://hl7.org/fhir/R4/medicinalproductpackaged.html#MedicinalProductPackaged).

> Nota da tradução: na especificação R4, o Scope and Usage de MedicinalProductManufactured repete o texto de MedicinalProduct.

#### MedicinalProductPackaged

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductpackaged.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

Produto medicinal em um recipiente que faz parte de uma embalagem, representando o conjunto completo que foi embalado para venda ou fornecimento.

Este recurso é referenciado por [MedicinalProduct](https://hl7.org/fhir/R4/medicinalproduct.html#MedicinalProduct) e [MedicinalProductAuthorization](https://hl7.org/fhir/R4/medicinalproductauthorization.html#MedicinalProductAuthorization).

#### MedicinalProductPharmaceutical

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductpharmaceutical.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

Composição qualitativa e quantitativa de um produto medicinal na forma farmacêutica aprovada para administração, de acordo com as informações regulamentadas do produto.

Observe que, em muitos casos, o produto farmacêutico é igual ao item fabricado. No entanto, há casos em que o item fabricado precisa passar por uma transformação antes de ser administrado ao paciente (como produto farmacêutico), e os dois não são iguais.

Este recurso é referenciado por [MedicinalProduct](https://hl7.org/fhir/R4/medicinalproduct.html#MedicinalProduct).

#### MedicinalProductUndesirableEffect

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/medicinalproductundesirableeffect.html)

Um desfecho negativo potencial do uso de um produto medicinal. Isso faz parte das informações de definição de um produto e não está relacionado a nenhum uso real específico de um medicamento. Veja também AdverseEvent, que é para eventos reais (ou quase erros), e AllergyIntolerance.

Este recurso é referenciado por [MedicinalProductIndication](https://hl7.org/fhir/R4/medicinalproductindication.html#MedicinalProductIndication).

#### SubstanceNucleicAcid

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/substancenucleicacid.html)

A especificação R4 não traz texto de escopo para este recurso, apenas a indicação de que ele é referenciado por [SubstanceSpecification](https://hl7.org/fhir/R4/substancespecification.html#SubstanceSpecification).

#### SubstancePolymer

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/substancepolymer.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

Este recurso é referenciado por [SubstanceSpecification](https://hl7.org/fhir/R4/substancespecification.html#SubstanceSpecification).

#### SubstanceProtein

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/substanceprotein.html)

A especificação R4 não traz texto de escopo para este recurso, apenas a indicação de que ele é referenciado por [SubstanceSpecification](https://hl7.org/fhir/R4/substancespecification.html#SubstanceSpecification).

#### SubstanceReferenceInformation

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/substancereferenceinformation.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

Este recurso é referenciado por [SubstanceSpecification](https://hl7.org/fhir/R4/substancespecification.html#SubstanceSpecification).

#### SubstanceSpecification

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/substancespecification.html)

**Este recurso ainda está em desenvolvimento e em revisão pelos grupos de trabalho competentes. No momento, é considerado apenas um recurso em rascunho, não adequado para implementação em produção.**

Este recurso é referenciado por [MedicinalProductContraindication](https://hl7.org/fhir/R4/medicinalproductcontraindication.html#MedicinalProductContraindication), [MedicinalProductIndication](https://hl7.org/fhir/R4/medicinalproductindication.html#MedicinalProductIndication) e por ele mesmo.

#### SubstanceSourceMaterial

**Maturidade:** 0 · [Página R4](https://hl7.org/fhir/R4/substancesourcematerial.html)

A especificação R4 não traz texto de escopo para este recurso, apenas a indicação de que ele é referenciado por [SubstanceSpecification](https://hl7.org/fhir/R4/substancespecification.html#SubstanceSpecification).
