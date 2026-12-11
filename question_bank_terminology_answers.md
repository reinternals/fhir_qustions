# Answer Key — Practice Questions: Terminology and Profiles

Questions: [question_bank_terminology.md](question_bank_terminology.md). All references are to FHIR R4 (`https://hl7.org/fhir/R4/`).

## Quick key

| Q | A | Q | A | Q | A | Q | A | Q | A |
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

**Scoring by topic:**

| Block | Questions | Topic |
|-------|-----------|-------|
| 5A | 201–212 | Code systems and value sets |
| 5B | 213–222 | Bindings and coded data types |
| 5C | 223–228 | Terminology services |
| 5D | 229–238 | StructureDefinition and profiling basics |
| 5E | 239–250 | Slicing, constraints and extensions in profiles |

---

## 5A. Code systems and value sets

**Q201 — B.** A CodeSystem "declares the existence of and describes a code system or code system supplement and its key properties". A ValueSet selects codes from code systems for a use; a ConceptMap maps between them. [codesystem](https://hl7.org/fhir/R4/codesystem.html)

**Q202 — D.** `CodeSystem.content` is `not-present | example | fragment | complete | supplement`. `not-present`: "None of the concepts defined by the code system are included in the code system resource" (common for large external systems such as SNOMED CT). [codesystem](https://hl7.org/fhir/R4/codesystem.html), [codesystem-content-mode](https://hl7.org/fhir/R4/codesystem-content-mode.html)

**Q203 — A.** A value set has two parts: the `compose` (the "Content Logical Definition": include and exclude rules) and the `expansion` (the list of codes that results from it). [valueset](https://hl7.org/fhir/R4/valueset.html)

**Q204 — C.** A `filter` selects codes by property; `op` = `is-a` includes the concept and all its descendants. A `concept` list would include only the codes listed. [valueset](https://hl7.org/fhir/R4/valueset.html), [filter-operator](https://hl7.org/fhir/R4/valueset-filter-operator.html)

**Q205 — C.** `compose.exclude` removes codes from the set defined by the includes: "Exclude one or more codes from the value set". [valueset](https://hl7.org/fhir/R4/valueset.html)

**Q206 — A.** An include that names a system without concepts or filters includes "all the codes" of that code system. [valueset](https://hl7.org/fhir/R4/valueset.html)

**Q207 — D.** The expansion is the list of codes at a point in time (`expansion.timestamp`), computed from the compose; it can change when the underlying code systems change, so it is usually generated on demand with `$expand`. [valueset](https://hl7.org/fhir/R4/valueset.html#expansion)

**Q208 — B.** `Coding.version` is "the version of the code system which was used when choosing this code". [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding)

**Q209 — A.** `Coding.userSelected`: "Indicates that this coding was chosen by a user directly - e.g. off a pick list of available items (codes or displays)". [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding)

**Q210 — D.** The meaning of a Coding is carried by `system` + `code`. `display` is "a representation of the meaning of the code in the system, following the rules of the system"; a display that does not match is an error in the data, and validators normally report it. [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding), [terminologies](https://hl7.org/fhir/R4/terminologies.html)

**Q211 — B.** A code system supplement (`content` = `supplement`, with `supplements` pointing to the base) adds designations and properties to an existing code system "without changing the code system itself". [codesystem#supplements](https://hl7.org/fhir/R4/codesystem.html#supplements)

**Q212 — C.** NamingSystem is "a curated namespace that issues unique symbols within that namespace for the identification of concepts, people, devices, etc."; it lists the unique ids (OID, URI) that identify it. [namingsystem](https://hl7.org/fhir/R4/namingsystem.html)

## 5B. Bindings and coded data types

**Q213 — A.** Preferred: "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant." [terminologies#preferred](https://hl7.org/fhir/R4/terminologies.html#preferred)

**Q214 — D.** From strongest to weakest: required, extensible, preferred, example. [terminologies#strength](https://hl7.org/fhir/R4/terminologies.html#strength)

**Q215 — B.** Bindings apply to coded types (`code`, `Coding`, `CodeableConcept`) and also to `Quantity` (for units), `string` and `uri`. A boolean has no codes to bind. [terminologies#binding](https://hl7.org/fhir/R4/terminologies.html#binding)

**Q216 — C.** Profiles can only make a binding stronger. An extensible binding can become required; a profile cannot weaken it or remove it. [profiling#binding](https://hl7.org/fhir/R4/profiling.html#binding)

**Q217 — A.** With a required binding in the base, a profile may only bind to a value set that contains a subset of the base value set's codes; adding codes would break the base rules. [profiling#binding](https://hl7.org/fhir/R4/profiling.html#binding)

**Q218 — B.** A Coding is "a reference to a code defined by a terminology system": one system, one code. A CodeableConcept holds several Codings for the same concept. [datatypes#Coding](https://hl7.org/fhir/R4/datatypes.html#Coding), [datatypes#CodeableConcept](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q219 — D.** `Quantity.unit` is a human-readable unit; `system` + `code` give "a computer processable form of the unit in some unit representation system" (UCUM). [datatypes#Quantity](https://hl7.org/fhir/R4/datatypes.html#Quantity)

**Q220 — C.** `CodeableConcept.text`: "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user." [datatypes#CodeableConcept](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q221 — D.** The codings of a CodeableConcept are alternative representations of one concept (for example the same concept in SNOMED CT and a local system). Two different problems are two Conditions. [datatypes#CodeableConcept](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q222 — A.** `CodeSystem.caseSensitive`: "If code comparison is case sensitive when codes within this system are compared to each other". With `true`, `abc` and `ABC` are different codes. [codesystem](https://hl7.org/fhir/R4/codesystem.html)

## 5C. Terminology services

**Q223 — C.** `$expand` has a `filter` parameter, "a text filter that is applied to restrict the codes that are returned", intended for type-ahead. `GET [base]/ValueSet?name=` searches value set resources, not codes. [valueset-operation-expand](https://hl7.org/fhir/R4/valueset-operation-expand.html)

**Q224 — B.** `CodeSystem/$subsumes` "tests the subsumption relationship between code/Coding A and code/Coding B" and returns equivalent, subsumes, subsumed-by or not-subsumed. [codesystem-operation-subsumes](https://hl7.org/fhir/R4/codesystem-operation-subsumes.html)

**Q225 — A.** `ConceptMap/$translate` translates a code from one value set or code system to another using concept maps; `targetsystem` names the target code system. [conceptmap-operation-translate](https://hl7.org/fhir/R4/conceptmap-operation-translate.html)

**Q226 — D.** `$validate-code` returns a Parameters resource with `result` (boolean), and optionally `message` and `display`. A code that is not in the value set is a successful operation with `result` = false. [valueset-operation-validate-code](https://hl7.org/fhir/R4/valueset-operation-validate-code.html)

**Q227 — C.** TerminologyCapabilities documents "a set of capabilities (behaviors) of a FHIR Terminology Server"; a server returns it at `GET [base]/metadata?mode=terminology`. [terminologycapabilities](https://hl7.org/fhir/R4/terminologycapabilities.html), [terminology-service](https://hl7.org/fhir/R4/terminology-service.html)

**Q228 — B.** `$expand` takes `count` (how many codes to return in a partial page) and `offset` (where to start if a subset is desired) to page through large expansions. `_count` is a search parameter. [valueset-operation-expand](https://hl7.org/fhir/R4/valueset-operation-expand.html)

## 5D. StructureDefinition and profiling basics

**Q229 — B.** `derivation` is `specialization | constraint`. Profiles are `constraint`; `specialization` is used for the base resources and data types. [structuredefinition](https://hl7.org/fhir/R4/structuredefinition.html)

**Q230 — A.** `baseDefinition` is the canonical URL of "the definition that is the base structure for this type"; `type` names the resource or data type constrained. [structuredefinition](https://hl7.org/fhir/R4/structuredefinition.html)

**Q231 — C.** The differential "describes the differences from the base definition"; the snapshot is "a complete set of elements" with all inherited rules applied. [structuredefinition](https://hl7.org/fhir/R4/structuredefinition.html), [profiling](https://hl7.org/fhir/R4/profiling.html)

**Q232 — D.** Profiles constrain existing elements; they cannot add new ones. New data goes in extensions. [profiling](https://hl7.org/fhir/R4/profiling.html)

**Q233 — A.** "Restrict the types of the element", for example restricting value[x] to one type, is one of the allowed changes. [profiling](https://hl7.org/fhir/R4/profiling.html)

**Q234 — B.** A profile can reduce the allowed target types and point to specific profiles with `targetProfile`; it cannot add targets or change the data type. [profiling](https://hl7.org/fhir/R4/profiling.html), [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q235 — D.** `pattern[x]`: the instance must contain the values in the pattern, and may have other content. `fixed[x]`: the value must be exactly the fixed value, with nothing added. [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q236 — C.** `min` = 1 makes the element mandatory in the profile. `mustSupport` alone does not; its meaning is defined by the profile or guide. [profiling#cardinality](https://hl7.org/fhir/R4/profiling.html#cardinality), [conformance-rules#mustSupport](https://hl7.org/fhir/R4/conformance-rules.html#mustSupport)

**Q237 — B.** An extension definition is a StructureDefinition with `kind` = `complex-type`, `type` = `Extension`, `derivation` = `constraint` and the Extension base definition; `context` states where it can be used. [defining-extensions](https://hl7.org/fhir/R4/defining-extensions.html)

**Q238 — A.** A canonical reference can include a version after a vertical bar: `[url]|[version]`. [references#canonical](https://hl7.org/fhir/R4/references.html#canonical)

## 5E. Slicing, constraints and extensions in profiles

**Q239 — C.** Slicing divides a repeating element into "a set of subsets" (slices), each with its own rules. [profiling#slicing](https://hl7.org/fhir/R4/profiling.html#slicing)

**Q240 — D.** Discriminator types are `value | exists | pattern | type | profile`. Slices identified by the value of `Identifier.system` use `type` = `value`, `path` = `system`. [profiling#discriminator](https://hl7.org/fhir/R4/profiling.html#discriminator)

**Q241 — A.** `rules` is `closed | open | openAtEnd`. `closed`: "No additional content is allowed other than that described by the slices in this profile". `openAtEnd` is option D. [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q242 — C.** Extensions are sliced by `url` with discriminator type `value`; this slicing is predefined for `extension` and `modifierExtension`. [profiling#slicing](https://hl7.org/fhir/R4/profiling.html#slicing)

**Q243 — B.** Element ids name a slice with a colon after the element path: `Patient.identifier:mrn`. [elementdefinition#id](https://hl7.org/fhir/R4/elementdefinition.html#id)

**Q244 — D.** `ElementDefinition.constraint` holds invariants: `key`, `severity` (error or warning), `human` (the description) and `expression` (FHIRPath). [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html), [conformance-rules#constraints](https://hl7.org/fhir/R4/conformance-rules.html#constraints)

**Q245 — C.** Constraint severity is `error | warning`. A violated warning constraint does not make the instance non-conformant; validators report it as a warning. [elementdefinition](https://hl7.org/fhir/R4/elementdefinition.html)

**Q246 — A.** `StructureDefinition.context` "identifies the types of resource or data type elements to which the extension can be applied" (type `element`, `extension` or `fhirpath`, plus an expression). [defining-extensions#context](https://hl7.org/fhir/R4/defining-extensions.html#context)

**Q247 — D.** A complex extension has sub-extensions instead of a value: "an extension SHALL have either a value ... or sub-extensions, but not both". Sub-extensions usually have relative urls. [extensibility](https://hl7.org/fhir/R4/extensibility.html#Extension), [defining-extensions](https://hl7.org/fhir/R4/defining-extensions.html)

**Q248 — B.** A profile adds an extension by slicing `extension` and constraining a slice to the extension definition (`type.profile` = its canonical URL); `min` = 1 makes it mandatory. [profiling#extensions](https://hl7.org/fhir/R4/profiling.html#extensions)

**Q249 — A.** ImplementationGuide is "a set of rules about how FHIR is used to solve a particular problem"; it lists its resources (`definition.resource`) and dependencies (`dependsOn`). [implementationguide](https://hl7.org/fhir/R4/implementationguide.html)

**Q250 — C.** Validators only know the profiles that are loaded into them. Profiles are distributed in packages (for example `hl7.fhir.us.core`) that have to be loaded, with their dependencies. [validation](https://hl7.org/fhir/R4/validation.html), [packages](https://registry.fhir.org/)
