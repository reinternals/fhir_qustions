# HL7 FHIR Foundational Implementer — Practice Questions: Terminology and Profiles

**Scope:** code systems, value sets, bindings, terminology services, StructureDefinition and profiling in FHIR R4. This continues [question_bank.md](question_bank.md) (1–150) and [question_bank_server.md](question_bank_server.md) (151–200).

| Block | Topic | Questions |
|-------|-------|----------:|
| 5A | Code systems and value sets | 201–212 |
| 5B | Bindings and coded data types | 213–222 |
| 5C | Terminology services | 223–228 |
| 5D | StructureDefinition and profiling basics | 229–238 |
| 5E | Slicing, constraints and extensions in profiles | 239–250 |

**Format:** same as the real exam: multiple choice, one best answer, closed book, FHIR R4.

**Answers:** in [question_bank_terminology_answers.md](question_bank_terminology_answers.md), with a rationale and the R4 spec page for each one.

---

# Part 5 — Terminology and Profiles

## 5A. Code systems and value sets

**Q201.** Which resource declares the existence of a set of codes and defines their meaning?

- A. ValueSet
- B. CodeSystem
- C. ConceptMap
- D. NamingSystem

**Q202.** A server holds a CodeSystem resource for SNOMED CT that carries only the metadata (url, name, version) and none of the concepts. Which value of `CodeSystem.content` fits?

- A. complete
- B. example
- C. supplement
- D. not-present

**Q203.** Which part of a ValueSet holds the rules (include and exclude) that define which codes it contains?

- A. `ValueSet.compose`
- B. `ValueSet.expansion`
- C. `ValueSet.expansion.contains`
- D. `ValueSet.concept`

**Q204.** A value set must contain the SNOMED CT concept 73211009 (diabetes mellitus) and all its descendants. How is this best defined?

- A. `compose.include` with `system` SNOMED CT and a `concept` list that contains only 73211009
- B. `compose.exclude` with `system` SNOMED CT and the code 73211009
- C. `compose.include` with `system` SNOMED CT and a `filter` with `property` = `concept`, `op` = `is-a`, `value` = `73211009`
- D. `expansion.contains` with the code 73211009

**Q205.** A code matches a `compose.include` rule and also a `compose.exclude` rule of the same value set. What is the result?

- A. The code is in the value set, because include is processed last
- B. The value set is invalid
- C. The code is not in the value set; exclusions take precedence
- D. The code is in the value set only if it has a display

**Q206.** A `compose.include` has a `system` but no `concept` and no `filter`. What does the value set contain?

- A. All the codes defined by that code system
- B. No codes
- C. Only the top-level codes of the code system
- D. Only the codes used in examples

**Q207.** Which statement about `ValueSet.expansion` is correct?

- A. It is the permanent definition of the value set and never changes
- B. It must always be included when a value set is published
- C. It holds the mapping between the value set and other code systems
- D. It is the list of codes that the value set contains at a given time, computed from the compose; it may change when the code systems change

**Q208.** A sender wants to state which edition and release of SNOMED CT its code comes from. Which element carries this?

- A. `Coding.system`
- B. `Coding.version`
- C. `Coding.display`
- D. `CodeableConcept.text`

**Q209.** What does `Coding.userSelected = true` indicate?

- A. This coding was chosen directly by the user, for example from a pick list
- B. The user typed the code by hand, so it may be invalid
- C. The coding was added by a translation service
- D. The coding is the only one allowed in the CodeableConcept

**Q210.** An Observation has a Coding with `system` = `http://loinc.org`, `code` = `8867-4` (heart rate) and `display` = `"Body weight"`. Which statement is correct?

- A. The display defines the meaning, so the Observation is a body weight
- B. The Coding is valid as long as the code exists
- C. Receivers should use whichever of code and display they prefer
- D. The meaning comes from system + code; the display does not match the code system and should be corrected (validators usually report this)

**Q211.** An organization wants to add Portuguese display names to the concepts of a code system that it does not own, without changing the codes. What fits?

- A. A new CodeSystem that copies all the codes with new displays
- B. A CodeSystem with `content` = `supplement` that supplements the original code system
- C. A ConceptMap from the code system to itself
- D. Changing the display in every instance that uses the codes

**Q212.** An organization wants to publish that an OID and a URI both identify its patient identifier namespace. Which resource is designed for this?

- A. CodeSystem
- B. ValueSet
- C. NamingSystem
- D. Identifier

## 5B. Bindings and coded data types

**Q213.** What does a **preferred** binding mean?

- A. Instances are encouraged to draw from the specified codes for interoperability, but are not required to
- B. Instances must use a code from the value set whenever one applies
- C. Only codes from the value set are allowed
- D. The value set is only an illustration

**Q214.** Which list orders the binding strengths from the strongest to the weakest?

- A. extensible, required, preferred, example
- B. example, preferred, extensible, required
- C. required, preferred, extensible, example
- D. required, extensible, preferred, example

**Q215.** Which data type cannot have a terminology binding?

- A. Coding
- B. boolean
- C. Quantity
- D. string

**Q216.** A base element has an **extensible** binding. Which change may a profile make to this binding?

- A. Make it preferred
- B. Make it example
- C. Make it required, to a value set suitable for the element
- D. Remove the binding

**Q217.** A base element has a **required** binding to value set VS1. A profile binds the same element to value set VS2. When is this valid?

- A. When VS2 contains only codes that are also in VS1 (a subset)
- B. Always, because a profile can replace any binding
- C. When VS2 adds codes to VS1
- D. Only if the binding strength is changed to extensible

**Q218.** An element has data type `Coding` (0..1). The sender wants to send both a SNOMED CT code and a local code for the same concept. Which statement is correct?

- A. Put both codes in `Coding.code`, separated by a comma
- B. A Coding holds only one code; carrying several codes for the same concept needs a CodeableConcept
- C. Put the local code in `Coding.display`
- D. Repeat the element, because a Coding may repeat

**Q219.** An Observation has `"valueQuantity": { "value": 5, "unit": "milligram per deciliter", "system": "http://unitsofmeasure.org", "code": "mg/dL" }`. Which parts make the unit computable?

- A. `unit` only
- B. `value` and `unit`
- C. `unit` and `code`
- D. `system` and `code`

**Q220.** What does `CodeableConcept.text` represent?

- A. The display of the first Coding
- B. A comment from the clinician about the observation
- C. The concept in human language, as seen, selected or said by the user who entered the data
- D. A translation of the code into the receiver's language

**Q221.** A `Condition.code` CodeableConcept has two codings: a SNOMED CT code for type 2 diabetes and a local code for hypertension. What is wrong?

- A. Nothing; a CodeableConcept can hold any codes
- B. SNOMED CT cannot be used in Condition.code
- C. A local code cannot be combined with SNOMED CT
- D. All codings in one CodeableConcept should represent the same concept; two different problems need two Condition resources

**Q222.** A CodeSystem has `caseSensitive` = `true` and defines the code `ABC`. A sender uses `abc`. Which statement is correct?

- A. `abc` is not the same code; case must match exactly
- B. `abc` is accepted, because codes are always compared without case
- C. `abc` is valid only in JSON
- D. `abc` is valid if the display is `ABC`

## 5C. Terminology services

**Q223.** A form needs type-ahead: while the user types "diab", it must show the matching codes of a value set. Which request fits?

- A. `GET [base]/CodeSystem/$lookup?filter=diab`
- B. `GET [base]/ValueSet/$validate-code?url=[vs]&display=diab`
- C. `GET [base]/ValueSet/$expand?url=[vs]&filter=diab`
- D. `GET [base]/ValueSet?name=diab`

**Q224.** An application must find out whether one SNOMED CT concept is a descendant of (is subsumed by) another. Which operation fits?

- A. `ValueSet/$expand`
- B. `CodeSystem/$subsumes`
- C. `ConceptMap/$translate`
- D. `CodeSystem/$lookup`

**Q225.** An application must convert a local lab code into the corresponding LOINC code, using the mappings the laboratory published. Which request fits?

- A. `GET [base]/ConceptMap/$translate?system=http://lab.example.org/codes&code=GLU&targetsystem=http://loinc.org`
- B. `GET [base]/CodeSystem/$lookup?system=http://lab.example.org/codes&code=GLU`
- C. `GET [base]/ValueSet/$expand?system=http://loinc.org&code=GLU`
- D. `GET [base]/CodeSystem/$subsumes?codeA=GLU&system=http://loinc.org`

**Q226.** A client calls `ValueSet/$validate-code` for a code that is not in the value set. What does the server return?

- A. 404 Not Found
- B. 422 Unprocessable Entity with an OperationOutcome
- C. 400 Bad Request
- D. 200 OK with a Parameters resource whose `result` is `false` (often with a `message`)

**Q227.** Where does a FHIR terminology server describe which code systems and terminology operations it supports?

- A. In a ValueSet named "capabilities"
- B. In the StructureDefinition of CodeSystem
- C. In a TerminologyCapabilities resource, returned by `GET [base]/metadata?mode=terminology`
- D. In the `meta.tag` of each CodeSystem

**Q228.** A value set contains 100,000 codes. A client wants only the first 20 of the expansion. Which request fits?

- A. `GET [base]/ValueSet/$expand?url=[vs]&_count=20&_sort=code`
- B. `GET [base]/ValueSet/$expand?url=[vs]&count=20` (and `offset` for the next ones)
- C. `GET [base]/ValueSet/$expand?url=[vs]&max=20`
- D. It is not possible; an expansion is always returned whole

## 5D. StructureDefinition and profiling basics

**Q229.** A StructureDefinition is a profile that constrains Observation. Which value of `StructureDefinition.derivation` does it have?

- A. specialization
- B. constraint
- C. extension
- D. profile

**Q230.** In a profile, which element states the structure from which the profile derives?

- A. `StructureDefinition.baseDefinition`
- B. `StructureDefinition.url`
- C. `StructureDefinition.context`
- D. `StructureDefinition.contextInvariant`

**Q231.** Which statement about the differential and snapshot of a StructureDefinition is correct?

- A. The differential is the full list of elements; the snapshot shows only the changes
- B. Both always contain the same elements
- C. The differential states only what the profile changes from its base; the snapshot is the full, computed set of elements
- D. The snapshot is optional and the differential is forbidden in profiles

**Q232.** Which of the following can a profile NOT do?

- A. Make an optional element mandatory
- B. Restrict an element's types to a subset of the base types
- C. Add an invariant
- D. Add a new element `Patient.favoriteColor` directly to the resource

**Q233.** A profile restricts `Observation.value[x]` to the type Quantity only. Is this allowed?

- A. Yes; a profile can restrict a choice element to a subset of its types
- B. No; choice elements cannot be changed
- C. Only if the profile also adds an extension
- D. Only for vital signs

**Q234.** Base `Observation.subject` is `Reference(Patient | Group | Device | Location)`. Which change can a profile make?

- A. Add Practitioner as a target
- B. Restrict it to `Reference(Patient)`, optionally to a specific Patient profile in `targetProfile`
- C. Change it from Reference to string
- D. Make it a contained resource

**Q235.** A profile requires that `Observation.category` contains the coding `vital-signs`, but it must still allow other codings and text in the same CodeableConcept. What should it use?

- A. `fixedCodeableConcept`
- B. `defaultValueCodeableConcept`
- C. `maxValue`
- D. `patternCodeableConcept`

**Q236.** A profile sets `Patient.name` with `min` = 1 and `mustSupport` = true. A sending system has no name for a patient and sends no `name`. What is the result?

- A. The instance conforms, because mustSupport means the element is optional
- B. The instance conforms, because the base cardinality is 0..*
- C. The instance does not conform, because `min` = 1 makes the element mandatory in this profile
- D. The instance conforms if the narrative contains a name

**Q237.** A StructureDefinition defines an extension. Which set of values is correct?

- A. `kind` = `resource`, `type` = `Patient`, `derivation` = `specialization`
- B. `kind` = `complex-type`, `type` = `Extension`, `derivation` = `constraint`, `baseDefinition` = `http://hl7.org/fhir/StructureDefinition/Extension`
- C. `kind` = `logical`, `type` = `Extension`, no baseDefinition
- D. `kind` = `primitive-type`, `type` = `string`, `derivation` = `constraint`

**Q238.** A resource must claim conformance to version 1.2.0 of the profile `http://example.org/fhir/StructureDefinition/my-patient`. How is this written in `meta.profile`?

- A. `"http://example.org/fhir/StructureDefinition/my-patient|1.2.0"`
- B. `"http://example.org/fhir/StructureDefinition/my-patient/1.2.0"`
- C. `"http://example.org/fhir/StructureDefinition/my-patient?version=1.2.0"`
- D. `"my-patient#1.2.0"`

## 5E. Slicing, constraints and extensions in profiles

**Q239.** A profile requires that `Patient.identifier` contains exactly one MRN (system `http://hospital.example.org/mrn`) and may contain one national id, each with its own rules. Which technique is used?

- A. Two new elements, `Patient.mrn` and `Patient.nationalId`
- B. Two extensions on Patient
- C. Slicing `Patient.identifier`, with a slice for each kind of identifier
- D. A ConceptMap between the identifier systems

**Q240.** In the slicing of Q239, the slices are told apart by `Identifier.system`. How is the discriminator defined?

- A. `type` = `type`, `path` = `system`
- B. `type` = `profile`, `path` = `$this`
- C. `type` = `exists`, `path` = `value`
- D. `type` = `value`, `path` = `system`

**Q241.** A slicing has `rules` = `closed`. What does this mean?

- A. No repetitions other than those that match one of the defined slices are allowed
- B. The slices must appear in a fixed order
- C. Other repetitions are allowed anywhere
- D. Other repetitions are allowed only at the end

**Q242.** How are extensions usually sliced in a profile (for example, `Patient.extension`)?

- A. By `Extension.id`, with discriminator type `exists`
- B. By position in the array
- C. By `url`, with discriminator type `value`
- D. By `value[x]`, with discriminator type `type`

**Q243.** A profile defines a slice named `mrn` on `Patient.identifier`. What is the `ElementDefinition.id` of that slice?

- A. `Patient.identifier.mrn`
- B. `Patient.identifier:mrn`
- C. `Patient.mrn`
- D. `Patient.identifier[mrn]`

**Q244.** A profile must add the rule "if `Observation.status` is final, a value or a dataAbsentReason must be present". How is this expressed?

- A. As free text in `ElementDefinition.comment`
- B. As a new binding
- C. As an extension on Observation
- D. As an `ElementDefinition.constraint` with a `key`, a `severity`, a `human` description and a FHIRPath `expression`

**Q245.** An instance violates a profile constraint whose `severity` is `warning`. What is the result?

- A. The instance is rejected
- B. The constraint is ignored by validators
- C. The instance still conforms; validators report the issue as a warning
- D. The profile becomes invalid

**Q246.** In an extension definition, what does `StructureDefinition.context` state?

- A. Where the extension may be used, for example on the Patient resource or on a specific element
- B. The value type of the extension
- C. The clinical context in which the data was collected
- D. The implementation guide that owns the extension

**Q247.** Which statement about a complex extension (one made of sub-extensions) is correct?

- A. The outer extension has a `value[x]` and the sub-extensions have no url
- B. Sub-extensions must use full canonical URLs
- C. Complex extensions are not allowed in R4
- D. The outer extension has the full canonical url and no value[x]; each sub-extension has its own (often relative) url, such as `"url": "city"`, and a value

**Q248.** A profile must require that every Patient carries the `patient-birthPlace` extension. How is this done?

- A. By adding `birthPlace` as a new element
- B. By slicing `Patient.extension`, with a slice whose `type.profile` is the extension's canonical URL and whose `min` is 1
- C. By setting `mustSupport` = true on `Patient.address`
- D. By adding the extension to `Patient.modifierExtension`

**Q249.** Which resource describes an implementation guide as a whole, including the artifacts it defines and the other guides it depends on?

- A. ImplementationGuide
- B. CapabilityStatement
- C. StructureDefinition
- D. Bundle of type `collection`

**Q250.** A team validates instances against a US Core profile with the FHIR Validator, and the validator reports that it cannot find the profile. What is the usual fix?

- A. Remove `meta.profile` from the instance
- B. Copy the profile's elements into the instance
- C. Load the implementation guide package (for example `hl7.fhir.us.core`) and its dependencies into the validator
- D. Change the instance's `resourceType`
