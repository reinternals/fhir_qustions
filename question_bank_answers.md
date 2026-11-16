# Answer Key — HL7 FHIR Foundational Implementer Reinforcement Question Bank

Questions: [question_bank.md](question_bank.md). All references are to FHIR R4 (`https://hl7.org/fhir/R4/`).

## Quick key

| Q | A | Q | A | Q | A | Q | A | Q | A |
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

Part 3 (extra practice):

| Q | A | Q | A | Q | A | Q | A | Q | A |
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

**Scoring by competency** (to see where to study next):

| Block | Questions | Competency in the study guide |
|-------|-----------|-------------------------------|
| 1A | 1–13 | Select resources based on a use case |
| 1B | 14–30 | Determine suitability of an element (cardinality, flags, data types) |
| 1C | 31–40 | Interpret terminology requirements for an element |
| 1D | 41–45 | Determine the correct reference mechanism |
| 1E | 46–60 | Determine search capability for resources |
| 1F | 61–64 | Select a suitable extension |
| 2A | 65–79 | Troubleshoot validation errors |
| 2B | 80–95 | Troubleshoot REST API server errors |
| 2C | 96–100 | Apply profile rules to validate a resource instance |
| 3A | 101–114 | Exchange paradigms and resources for a use case |
| 3B | 115–124 | Understanding implementation guides (select guide and profiles) |
| 3C | 125–137 | Use search parameters for resources |
| 3D | 138–150 | Interpret API responses (status codes, headers, Bundles) |

---

## Part 1 — Resource Model and Structure

### 1A. Select resources

**Q1 — C.** ServiceRequest is "a record of a request for service such as diagnostic investigations, treatments, or operations to be performed". DiagnosticReport and Observation are the results; Task tracks the work. [servicerequest](https://hl7.org/fhir/R4/servicerequest.html)

**Q2 — D.** MedicationStatement is "a record of a medication that is being consumed by a patient"; the source can be the patient, and it covers non-prescription drugs. The other three refer to specific events (order, dispense, administration). [medicationstatement](https://hl7.org/fhir/R4/medicationstatement.html)

**Q3 — A.** MedicationAdministration "describes the event of a patient consuming or otherwise being administered a medication". [medicationadministration](https://hl7.org/fhir/R4/medicationadministration.html)

**Q4 — B.** DiagnosticReport has `result` (references to Observations), `conclusion` and `presentedForm` (Attachment with the report as issued). [diagnosticreport](https://hl7.org/fhir/R4/diagnosticreport.html)

**Q5 — D.** Provenance "tracks information about the activity that created, revised, deleted, or signed a version of a resource" and is the basis for "assessing authenticity, enabling trust". [provenance](https://hl7.org/fhir/R4/provenance.html)

**Q6 — A.** AuditEvent is "a record of an event made for purposes of maintaining a security log". It is created as events such as read/query occur. Provenance is about the origin of the content, not about its usage. [auditevent](https://hl7.org/fhir/R4/auditevent.html)

**Q7 — C.** Task "describes an activity that can be performed and tracks the state of completion of that activity". `Task.focus`/`basedOn` point at the request, `Task.owner` is who is responsible, and `Task.status` goes through requested, accepted, in-progress, completed. [task](https://hl7.org/fhir/R4/task.html)

**Q8 — B.** PractitionerRole is "a specific set of Roles/Locations/specialties/services that a practitioner may perform at an organization". One Practitioner, two PractitionerRoles. [practitionerrole](https://hl7.org/fhir/R4/practitionerrole.html)

**Q9 — D.** FamilyMemberHistory records "significant health conditions for a person related to the patient". A Condition's subject would be the patient, not the father. [familymemberhistory](https://hl7.org/fhir/R4/familymemberhistory.html)

**Q10 — C.** `Observation.performer` allows Practitioner, PractitionerRole, Organization, CareTeam, Patient and RelatedPerson. `Patient.contact` is a BackboneElement inside Patient and cannot be the target of a reference. [observation](https://hl7.org/fhir/R4/observation.html), [relatedperson](https://hl7.org/fhir/R4/relatedperson.html)

**Q11 — A.** Slot is "a slot of time on a schedule that may be available for booking appointments". Schedule is the container for slots; Appointment is the booking. [slot](https://hl7.org/fhir/R4/slot.html)

**Q12 — D.** DocumentReference is "a reference to a document of any kind" that "provides metadata about the document so that the document can be discovered and managed"; scanned paper and PDFs are in scope. Binary only holds the raw content. [documentreference](https://hl7.org/fhir/R4/documentreference.html)

**Q13 — B.** MedicationRequest is a request; MedicationDispense (and MedicationAdministration) are events that fulfil it. In the other options the first resource is not a request. [workflow](https://hl7.org/fhir/R4/workflow.html)

### 1B. Elements, cardinality and flags

**Q14 — B.** `0..*` means minimum 0 (optional) and no maximum (may repeat). `Σ` means the element is part of the summary set. [formats](https://hl7.org/fhir/R4/formats.html#table)

**Q15 — C.** `?!` = "This element is a modifying element". `S` = must be supported, `Σ` = summary, `I` = defines or is affected by constraints. [formats](https://hl7.org/fhir/R4/formats.html#table)

**Q16 — D.** The modifier elements of Patient are `active`, `deceased[x]` and `link`. [patient](https://hl7.org/fhir/R4/patient.html)

**Q17 — B.** Implementations "SHALL check for modifiers" and, when one is present on data they process, must understand it, reject the instance, treat the content as for rendering only, ask a human to check it, or carry a warning with the data. Silently ignoring it is never allowed. An unrecognized non-modifier extension, in contrast, can be ignored. [extensibility](https://hl7.org/fhir/R4/extensibility.html#modifierExtension)

**Q18 — C.** "No elements are flagged as mustSupport=true as part of the base specification". When a profile sets it, "it SHALL also make clear exactly what kind of 'support' is required". [conformance-rules](https://hl7.org/fhir/R4/conformance-rules.html#mustSupport)

**Q19 — A.** In base R4 Observation only `status` (1..1) and `code` (1..1) are mandatory. `subject` is 0..1. [observation](https://hl7.org/fhir/R4/observation.html)

**Q20 — D.** `value[x]` is a choice element with cardinality 0..1: it appears once, and its name carries the single data type used (`valueQuantity` or `valueString`). [formats](https://hl7.org/fhir/R4/formats.html#choice)

**Q21 — B.** `Patient.deceased[x]` allows boolean or dateTime, so the JSON property is `deceasedBoolean` or `deceasedDateTime`. A property named just `deceased` does not exist, and "unknown" is not a valid dateTime. [patient](https://hl7.org/fhir/R4/patient.html)

**Q22 — A.** Constraint on Observation: "dataAbsentReason SHALL only be present if Observation.value[x] is not present". [observation](https://hl7.org/fhir/R4/observation.html#invs)

**Q23 — B.** `Observation.component` (0..*, BackboneElement) holds component results, each with its own `code` (1..1) and `value[x]`. Blood pressure is the standard example. [observation](https://hl7.org/fhir/R4/observation.html)

**Q24 — C.** A profile can only restrict: "Profiles cannot break the rules established in the base specification". Base 1..1 to 0..1 is not allowed; 0..* to 1..* or 1..1, and 0..1 to 0..0, are allowed. [profiling](https://hl7.org/fhir/R4/profiling.html#cardinality)

**Q25 — C.** The `id` type is `[A-Za-z0-9\-\.]{1,64}`: letters, digits, hyphen and dot, at most 64 characters. Underscore and `#` are not allowed. [datatypes](https://hl7.org/fhir/R4/datatypes.html#id)

**Q26 — D.** dateTime allows YYYY, YYYY-MM, YYYY-MM-DD or a full date and time, but "if hours and minutes are specified, a time zone SHALL be populated". [datatypes](https://hl7.org/fhir/R4/datatypes.html#dateTime)

**Q27 — B.** Business identifiers go in `identifier` (system + value). `Resource.id` is the logical id on a server, not a business identifier. [resource](https://hl7.org/fhir/R4/resource.html#identifiers)

**Q28 — D.** `component` is a BackboneElement: an element defined inside the resource, with its own children. BackboneElement has both `extension` and `modifierExtension`. [backboneelement](https://hl7.org/fhir/R4/backboneelement.html)

**Q29 — B.** `Quantity.comparator` (`<`, `<=`, `>=`, `>`) is a modifier: "if the comparator is '<', then the real value is < stated value". [datatypes](https://hl7.org/fhir/R4/datatypes.html#Quantity)

**Q30 — A.** "The logical id of a resource changes as it moves from server to server"; the business identifier, in the `identifier` element, stays with the entity. On one server, the id never changes once assigned. [resource](https://hl7.org/fhir/R4/resource.html#id)

### 1C. Terminology

**Q31 — C.** `Patient.gender` is a `code` (a plain string in JSON) with a required binding to `male | female | other | unknown`. "F" is not in the value set, and a `code` is not an object. [patient](https://hl7.org/fhir/R4/patient.html)

**Q32 — D.** CodeableConcept = zero or more Codings (each with system, code, display) plus `text`. [datatypes](https://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

**Q33 — B.** Required binding on a CodeableConcept: "at least one Coding element SHALL be present", "one of the Coding values SHALL be from the specified value set", and text "is not an acceptable substitute for the required code". [terminologies](https://hl7.org/fhir/R4/terminologies.html#required)

**Q34 — C.** Extensible: the concept "SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated". Extra codings may be added in a CodeableConcept. [terminologies](https://hl7.org/fhir/R4/terminologies.html#extensible)

**Q35 — A.** Extensible: "if no applicable code exists in the value set alternate code(s) from outside the value set may be used instead", and if no codes are available "text alone (in CodeableConcept.text) may be used". [terminologies](https://hl7.org/fhir/R4/terminologies.html#extensible)

**Q36 — D.** Example binding: "Instances are not expected or even encouraged to draw from the specified value set." Option B describes something closer to a preferred binding. [terminologies](https://hl7.org/fhir/R4/terminologies.html#example)

**Q37 — A.** LOINC = `http://loinc.org`. Others worth memorizing: SNOMED CT = `http://snomed.info/sct`, UCUM = `http://unitsofmeasure.org`, RxNorm = `http://www.nlm.nih.gov/research/umls/rxnorm`. [terminologies-systems](https://hl7.org/fhir/R4/terminologies-systems.html)

**Q38 — B.** A ValueSet "specifies a set of codes defined by code systems that can be used in a specific context". The CodeSystem (SNOMED CT) defines the codes. [terminologies](https://hl7.org/fhir/R4/terminologies.html)

**Q39 — C.** ConceptMap defines mappings between concepts of different code systems or value sets; `$translate` uses it. [conceptmap](https://hl7.org/fhir/R4/conceptmap.html)

**Q40 — D.** A Quantity is an object; `value` is a decimal (JSON number, not quoted); `system` + `code` (UCUM) make the unit computable. A is not an object, B is not computable, C quotes the number and has no coded unit. [datatypes](https://hl7.org/fhir/R4/datatypes.html#Quantity)

### 1D. References

**Q41 — B.** `Reference.identifier` is the "logical reference, when literal reference is not known". `Reference.reference` must be a literal reference (relative or absolute URL, or `#id`). [references](https://hl7.org/fhir/R4/references.html#logical)

**Q42 — C.** Containment is for content that cannot be identified independently; it "SHOULD NOT be done when the content can be identified properly". [references](https://hl7.org/fhir/R4/references.html#contained)

**Q43 — D.** "Internal fragment references (start with '#') refer to contained resources." [references](https://hl7.org/fhir/R4/references.html#contained)

**Q44 — C.** A contained resource SHALL NOT contain nested resources (dom-2), "SHALL be referred to from elsewhere in the resource or SHALL refer to the containing resource" (dom-3), SHALL NOT have meta.versionId or meta.lastUpdated (dom-4), and has no independent existence on the server. [domainresource](https://hl7.org/fhir/R4/domainresource.html#invs)

**Q45 — B.** `Observation.subject` is `Reference(Patient | Group | Device | Location)`. A reference must point to one of the target types listed for the element. [observation](https://hl7.org/fhir/R4/observation.html)

### 1E. Search

**Q46 — C.** `identifier` is a token parameter: `[parameter]=[system]|[code]`. `_id` and `[base]/Patient/12345` use the logical id, not the MRN. [search#token](https://hl7.org/fhir/R4/search.html#token)

**Q47 — A.** `_lastUpdated` (like `_id`, `_tag`, `_profile`, `_security`) applies to all resources. The others are defined per resource type. [search#all](https://hl7.org/fhir/R4/search.html#all)

**Q48 — D.** Different parameters are combined with `&` (AND). `patient` is a reference parameter and `code` a token parameter on Observation. [search](https://hl7.org/fhir/R4/search.html#combining)

**Q49 — B.** A comma separates alternative values of one parameter (OR). [search](https://hl7.org/fhir/R4/search.html#combining)

**Q50 — C.** Repeating a parameter means AND: "If a parameter repeats ... this matches a patient who" satisfies both. [search](https://hl7.org/fhir/R4/search.html#combining)

**Q51 — A.** Prefixes (`eq, ne, gt, lt, ge, le, sa, eb, ap`) go before the value: `birthdate=ge2000-01-01`. [search#prefix](https://hl7.org/fhir/R4/search.html#prefix)

**Q52 — D.** Default string search: the field "equals or starts with the supplied parameter value", case- and accent-insensitive. "Johnson" would need `:contains`. [search#string](https://hl7.org/fhir/R4/search.html#string)

**Q53 — B.** Chaining: `subject:Patient.name=peter` (the `:Patient` type is needed because subject can point to several types). [search#chaining](https://hl7.org/fhir/R4/search.html#chaining)

**Q54 — C.** Reverse chaining: `_has:[resource that refers]:[its reference parameter]:[its parameter]=value`. [search#has](https://hl7.org/fhir/R4/search.html#has)

**Q55 — D.** `_include=[source type]:[reference search parameter]` adds the resources that the matches refer to. [search#include](https://hl7.org/fhir/R4/search.html#include)

**Q56 — A.** `_revinclude` adds resources that refer to the matches: `_revinclude=Provenance:target`. [search#revinclude](https://hl7.org/fhir/R4/search.html#revinclude)

**Q57 — B.** `CapabilityStatement.rest.resource.searchParam` lists the search parameters supported for each resource type. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q58 — C.** `[base]/Patient/[id]/$everything` returns "all the information related to" the patient (that the user may access). [patient-operation-everything](https://hl7.org/fhir/R4/patient-operation-everything.html)

**Q59 — B.** `[base]/Observation/$lastn` returns the most recent observations grouped by code; without `max`, "only the most recent Observation in each group is returned". Option A returns one observation per page in total, not one per code. [observation-operation-lastn](https://hl7.org/fhir/R4/observation-operation-lastn.html)

**Q60 — A.** Quantity search: `[parameter]=[prefix][number]|[system]|[code]`. [search#quantity](https://hl7.org/fhir/R4/search.html#quantity)

### 1F. Extensions

**Q61 — D.** First check whether an existing extension meets the need (here `patient-birthPlace`), then compare its data type with the data. Define a new extension only if none fits. [extensibility](https://hl7.org/fhir/R4/extensibility.html), [extension registry](https://hl7.org/fhir/R4/extensibility-registry.html)

**Q62 — B.** `Extension.url` is 1..1, and "an extension SHALL have either a value (i.e. a value[x] element) or sub-extensions, but not both". [extensibility](https://hl7.org/fhir/R4/extensibility.html#Extension)

**Q63 — C.** For primitives, JSON uses "a JSON property with `_` prepended to the name of the element", which holds the id and/or extensions. [json](https://hl7.org/fhir/R4/json.html#primitive)

**Q64 — A.** The full canonical URL is required, and the value property name carries the type: `valueAddress`. [patient-birthPlace](https://hl7.org/fhir/R4/extension-patient-birthplace.html)

---

## Part 2 — Troubleshooting and Validation

### 2A. Validation errors

**Q65 — B.** `Patient.name` is 0..*; in JSON "arrays are used when the item might repeat, even if it does not repeat in a specific instance". [json](https://hl7.org/fhir/R4/json.html)

**Q66 — C.** A FHIR boolean is a JSON boolean; integer and decimal are JSON numbers. Only string-like types are quoted. [json](https://hl7.org/fhir/R4/json.html#primitive)

**Q67 — A.** `date` is YYYY, YYYY-MM or YYYY-MM-DD, with no time and no time zone. [datatypes](https://hl7.org/fhir/R4/datatypes.html#date)

**Q68 — D.** Required binding on a `code`: the value must be one of `male | female | other | unknown`. An implementer cannot change the binding strength of the base resource. [patient](https://hl7.org/fhir/R4/patient.html)

**Q69 — B.** `Observation.status` is 1..1, so the minimum cardinality is violated; add a valid status. An empty array is never valid JSON in FHIR. [observation](https://hl7.org/fhir/R4/observation.html)

**Q70 — C.** In XML, the "values of primitive types" are "in a `value` attribute", never as element text. [xml](https://hl7.org/fhir/R4/xml.html)

**Q71 — B.** `issue.expression` is a FHIRPath expression, and FHIRPath indexes start at 0, so `identifier[1]` is the second identifier. [operationoutcome](https://hl7.org/fhir/R4/operationoutcome.html), [fhirpath](https://hl7.org/fhir/R4/fhirpath.html)

**Q72 — D.** `issue.location` "is deprecated because it is XML specific. It is replaced by issue.expression". [operationoutcome](https://hl7.org/fhir/R4/operationoutcome.html)

**Q73 — C.** dom-6 is "(only) a best practice guideline", and a warning "is not important enough to cause the action to fail". [domainresource](https://hl7.org/fhir/R4/domainresource.html#invs), [issue-severity](https://hl7.org/fhir/R4/valueset-issue-severity.html)

**Q74 — A.** fatal: "caused the action to fail and no further checking could be performed"; error: "sufficiently important to cause the action to fail". warning and information do not cause failure. [issue-severity](https://hl7.org/fhir/R4/valueset-issue-severity.html)

**Q75 — B.** With an extensible binding, conformance depends on whether a code in the value set applies to the concept, which needs human review; that is why it is a warning to be reviewed, not something to ignore. [terminologies](https://hl7.org/fhir/R4/terminologies.html#extensible)

**Q76 — D.** `Extension.url` is 1..1 and "identifies the meaning of the extension". [extensibility](https://hl7.org/fhir/R4/extensibility.html#Extension)

**Q77 — B.** "JSON objects and arrays are never empty, and properties never have null values." `Patient.telecom` is optional, so the property is simply omitted. [json](https://hl7.org/fhir/R4/json.html)

**Q78 — C.** Issue type `invariant` means a content validation rule (constraint) failed, here "dataAbsentReason SHALL only be present if Observation.value[x] is not present". Severity `error` requires correction. [issue-type](https://hl7.org/fhir/R4/valueset-issue-type.html), [observation](https://hl7.org/fhir/R4/observation.html#invs)

**Q79 — D.** A profile may raise the minimum cardinality (0..* to 1..*). The instance stays valid base FHIR but does not conform to the profile until an identifier is added. [profiling](https://hl7.org/fhir/R4/profiling.html#cardinality)

### 2B. REST API errors

**Q80 — A.** 400 Bad Request: "resource could not be parsed or failed basic FHIR validation rules". [http](https://hl7.org/fhir/R4/http.html#create)

**Q81 — C.** 422 Unprocessable Entity: "the proposed resource violated applicable FHIR profiles or server business rules". [http](https://hl7.org/fhir/R4/http.html#create)

**Q82 — B.** "A GET for a deleted resource returns a 410 status code, whereas a GET for an unknown resource returns 404." [http](https://hl7.org/fhir/R4/http.html#read)

**Q83 — D.** Update: "If no id element is provided, or the id disagrees with the id in the URL, the server SHALL respond with an HTTP 400 error code." [http](https://hl7.org/fhir/R4/http.html#update)

**Q84 — A.** If the version in If-Match does not match, "the server returns a 412 Precondition Failed status code instead of updating the resource". [http](https://hl7.org/fhir/R4/http.html#concurrency)

**Q85 — C.** Conditional create: no match = create; one match = the server ignores the post and returns 200 OK; multiple matches = 412 Precondition Failed. [http](https://hl7.org/fhir/R4/http.html#ccreate)

**Q86 — B.** 403 Forbidden communicates "an Authorization failure"; 401 Unauthorized means authentication was attempted and failed (or is required). [security](https://hl7.org/fhir/R4/security.html)

**Q87 — D.** A successful search returns 200 OK and a searchset Bundle with "zero or more resources". A 4xx/5xx means the search could not be executed, "not that there are no matches". [http](https://hl7.org/fhir/R4/http.html#search)

**Q88 — B.** Servers SHOULD ignore unknown or unsupported parameters by default; "the client can determine what parameters the server used by examining the self link". `Prefer: handling=strict` asks for an error instead. [search#errors](https://hl7.org/fhir/R4/search.html#errors)

**Q89 — C.** "If the server refuses to delete resources of that type as a blanket policy, then it should return the 405 Method not allowed status code." The supported interactions are in `CapabilityStatement.rest.resource.interaction.code`. [http](https://hl7.org/fhir/R4/http.html#delete), [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q90 — D.** "If the server refuses to delete a resource because of reasons specific to that resource, such as referential integrity, it should return the 409 Conflict status code." [http](https://hl7.org/fhir/R4/http.html#delete)

**Q91 — A.** The capabilities interaction is `GET [base]/metadata`. [http](https://hl7.org/fhir/R4/http.html#capabilities)

**Q92 — C.** "In the case of a transaction all interactions or operations either succeed or fail together." [http](https://hl7.org/fhir/R4/http.html#transaction)

**Q93 — B.** In a batch "each entry is treated as if an individual interaction", and the batch-response Bundle has `entry.response.status` for each entry (it starts with the 3-digit HTTP code). [bundle](https://hl7.org/fhir/R4/bundle.html)

**Q94 — D.** 404 Not Found: "resource type not supported, or not a FHIR end-point". Resource type names are case-sensitive and singular: `Patient`. [http](https://hl7.org/fhir/R4/http.html#create)

**Q95 — B.** "415 Unsupported Media Type when the client posts a format that is not supported"; 406 Not Acceptable is for an `Accept` header requesting an unsupported format. The supported formats are in `CapabilityStatement.format`. [http](https://hl7.org/fhir/R4/http.html#mime-type)

### 2C. Profile validation

**Q96 — C.** `POST [base]/[Resource]/$validate` checks the content without storing it and returns an OperationOutcome. [resource-operation-validate](https://hl7.org/fhir/R4/resource-operation-validate.html)

**Q97 — A.** The `profile` parameter of `$validate` takes the canonical URL of the StructureDefinition. `_profile` is a search parameter over `meta.profile`, not a validation request. [resource-operation-validate](https://hl7.org/fhir/R4/resource-operation-validate.html)

**Q98 — D.** "This operation returns a 200 OK whether or not the resource is valid. A 4xx or 5xx error means that the validation itself could not be performed". The result is read from the OperationOutcome issues. [resource-operation-validate](https://hl7.org/fhir/R4/resource-operation-validate.html)

**Q99 — B.** Schema/Schematron "is the least capable - mainly because it is not connected to a terminology server"; Schematron generated for a profile can test cardinality and invariants "but not bindings, and slicing is not really supported well". The FHIR Validator covers structure, cardinality, values, bindings, invariants and profiles. Note that servers generally only validate against profiles already registered with them. [validation](https://hl7.org/fhir/R4/validation.html)

**Q100 — C.** `meta.profile` is "a list of profiles ... that this resource claims to conform to". It is a claim, not proof, and it does not replace the base rules. [resource](https://hl7.org/fhir/R4/resource.html#Meta)

---

## Part 3 — Extra practice

### 3A. Use cases

**Q101 — C.** A FHIR document is "a Bundle of resources of type "document" that has a Composition resource as the first resource"; it is "an immutable set of resources with a fixed presentation", attested, and may be signed. [documents](https://hl7.org/fhir/R4/documents.html)

**Q102 — A.** In messaging, "a "request message" is sent from a source application to a destination application when an event happens"; the Bundle has type `message` and a MessageHeader as first resource. [messaging](https://hl7.org/fhir/R4/messaging.html)

**Q103 — D.** Subscription defines a "push-based subscription from a server to another system". Its criteria are search strings, and the channel type is `rest-hook | websocket | email | sms | message`. [subscription](https://hl7.org/fhir/R4/subscription.html)

**Q104 — B.** Large extracts use `$export` with the asynchronous pattern (`Prefer: respond-async`, 202 Accepted, status polling). [async](https://hl7.org/fhir/R4/async.html)

**Q105 — A.** The RESTful API offers the simple create/read/update/delete interactions on individual resources. The exchange module lists five methods: RESTful API, Messaging, Documents, Services, and Database / Persistent Storage. [exchange-module](https://hl7.org/fhir/R4/exchange-module.html)

**Q106 — D.** EpisodeOfCare is "an association between a patient and an organization / healthcare provider(s) during which time encounters may occur"; it "is the container that can link a series of Encounters together" for a condition or problem. [episodeofcare](https://hl7.org/fhir/R4/episodeofcare.html)

**Q107 — B.** Questionnaire is the "structured set of questions" (the form definition); QuestionnaireResponse "provides a complete or partial list of answers to a set of questions". [questionnaireresponse](https://hl7.org/fhir/R4/questionnaireresponse.html)

**Q108 — C.** Consent is "a record of a healthcare consumer's choices, which permits or denies identified recipient(s) or recipient role(s)" to perform actions; this includes privacy consent directives. [consent](https://hl7.org/fhir/R4/consent.html)

**Q109 — A.** Coverage is the "financial instrument which may be used to reimburse or pay for health care products and services"; it includes insurance and self-payment. Claim is the request for payment. [coverage](https://hl7.org/fhir/R4/coverage.html)

**Q110 — D.** AdverseEvent is an "actual or potential/avoided event causing unintended physical injury resulting from or contributed to by medical care". AllergyIntolerance is a propensity (a risk on future exposure), not an event. [adverseevent](https://hl7.org/fhir/R4/adverseevent.html)

**Q111 — B.** "Use the Observation resource when a symptom is resolved without long term management, tracking"; "use Condition when a symptom requires long term management, tracking, or is used as a proxy for a diagnosis or problem that is not yet determined". [condition](https://hl7.org/fhir/R4/condition.html#bnr)

**Q112 — C.** "Appointment is used for establishing a date for the encounter, while Encounter is applicable to information about the actual Encounter." [encounter](https://hl7.org/fhir/R4/encounter.html#bnr)

**Q113 — B.** In a transaction "all interactions or operations either succeed or fail together", and the server replaces the references between entries with the ids it assigns ("Servers SHALL replace all matching links in the bundle"). In a batch each entry is independent. [http#transaction](https://hl7.org/fhir/R4/http.html#transaction)

**Q114 — A.** Goal "describes the intended objective(s) for a patient, group or organization care". CarePlan describes how the practitioners intend to deliver the care. [goal](https://hl7.org/fhir/R4/goal.html)

### 3B. Implementation guides

**Q115 — A.** The Implementation Guide Registry on fhir.org lists "the implementation guides defined by the FHIR community"; the full FHIR registry of packages is at registry.fhir.org. [IG registry](https://www.fhir.org/guides/registry/), [registry.fhir.org](https://registry.fhir.org/)

**Q116 — C.** US Core "defines the minimum constraints on the FHIR resources to create the US Core Profiles" and "documents the minimum FHIR RESTful interactions ... to access patient data"; it is the foundation for US realm guides. [US Core](https://hl7.org/fhir/us/core/)

**Q117 — D.** SMART App Launch "describes a set of foundational patterns based on OAuth 2.0 for client applications to authorize"; it covers EHR launch and standalone launch, and discovery at `.well-known/smart-configuration`. [SMART App Launch](https://hl7.org/fhir/smart-app-launch/)

**Q118 — B.** The IHE MHD profile "defines one standardized interface to health document sharing" and can be used as an API to a document sharing exchange that uses XDS (transactions such as Find Document References and Retrieve Document). [IHE MHD](https://profiles.ihe.net/ITI/MHD/)

**Q119 — C.** mCODE (minimal Common Oncology Data Elements) assembles "a core set of structured data elements for oncology electronic health records"; it is a US realm guide. [mCODE](https://hl7.org/fhir/us/mcode/)

**Q120 — A.** In US Core the menu "FHIR Artifacts" contains Profiles and Extensions, Search Parameters and Operations, Terminology, Capability Statements and Examples. Most published guides follow the same pattern (often one "Artifacts" page). [US Core profiles](https://hl7.org/fhir/us/core/profiles-and-extensions.html)

**Q121 — D.** A guide's CapabilityStatements state the interactions, search parameters, operations and profiles that conformant systems must support. [US Core capability statements](https://hl7.org/fhir/us/core/capability-statements.html)

**Q122 — B.** The bp profile derives from vitalsigns and fixes 85354-9 for the panel, 8480-6 for the systolic component and 8462-4 for the diastolic component, with UCUM `mm[Hg]`. [bp](https://hl7.org/fhir/R4/bp.html)

**Q123 — C.** The Vital Signs profile requires a `vital-signs` category, "one patient in Observation.subject" (1..1) and "a date and time in effectiveDateTime or effectivePeriod" (1..1). A profile may make optional elements mandatory. [vitalsigns](https://hl7.org/fhir/R4/vitalsigns.html), [observation-vitalsigns](https://hl7.org/fhir/R4/observation-vitalsigns.html)

**Q124 — B.** The Study Guide's wording: "Examine each implementation guide, read the scope, use cases, and interactions to determine appropriateness." [Study Guide](https://info.hl7.org/hubfs/Education/Brochures/HL7%20FHIR%20Foundational%20Implementer%20Exam%20Study%20Guide%20%281%29.pdf)

### 3C. Search

**Q125 — D.** Compartment search: `GET [base]/Patient/[id]/[type]?parameter(s)`. [search](https://hl7.org/fhir/R4/search.html#Introduction)

**Q126 — A.** Composite parameters join the component values with `$`: `component-code-value-quantity=http://loinc.org|8480-6$lt60` is the specification's own example. Option B does not tie the code and the value to the same component. [search#composite](https://hl7.org/fhir/R4/search.html#composite)

**Q127 — B.** A range is two AND-ed conditions on the same parameter with prefixes: `date=ge...&date=le...`. A comma means OR. [search#date](https://hl7.org/fhir/R4/search.html#date)

**Q128 — C.** A date with only the year is "equivalent to an interval" that covers the whole year, so any birth date in 1990 matches. [search#date](https://hl7.org/fhir/R4/search.html#date)

**Q129 — D.** `:not` reverses the code matching, and "this includes resources that have no value for the parameter", i.e. "patients that do not have a gender at all". [search#token](https://hl7.org/fhir/R4/search.html#token)

**Q130 — A.** `gender:missing=true` returns "all the resources that don't have a value for the gender parameter". [search#modifiers](https://hl7.org/fhir/R4/search.html#modifiers)

**Q131 — B.** In `_sort`, a `-` prefix "indicates decreasing order"; `_count` says "how many resources should be returned in a single page". [search#sort](https://hl7.org/fhir/R4/search.html#sort), [search#count](https://hl7.org/fhir/R4/search.html#count)

**Q132 — C.** `_summary=count` returns only the number of matches in `Bundle.total`, with no entries (`_count=0` is treated the same way). [search#summary](https://hl7.org/fhir/R4/search.html#summary)

**Q133 — A.** `_elements` takes a comma-separated list of base element names, as in `GET [base]/Patient?_elements=identifier,active,link`. [search#elements](https://hl7.org/fhir/R4/search.html#elements)

**Q134 — D.** `:exact` matches the whole string, including case and accents. Without a modifier the match is case-insensitive and "starts with". [search#string](https://hl7.org/fhir/R4/search.html#string)

**Q135 — B.** `GET [base]?_type=Observation,Condition&...`; when `_type` is used, "all other search parameters SHALL be common to all provided types" (`_lastUpdated` is). [search#_type](https://hl7.org/fhir/R4/search.html#_type)

**Q136 — C.** Search can also be `POST [base]/[type]/_search` with the parameters sent "as an application/x-www-form-urlencoded submission". [search#Introduction](https://hl7.org/fhir/R4/search.html#Introduction)

**Q137 — A.** Reference parameters accept `[id]`, `[type]/[id]` or `[url]`; `subject=Patient/23` (or `subject:Patient=23`) fixes the type. [search#reference](https://hl7.org/fhir/R4/search.html#reference)

### 3D. API responses

**Q138 — B.** Create: "The server returns a 201 Created HTTP status code, and SHALL also return a Location header", in the form `[base]/[type]/[id]/_history/[vid]` (without the history part if the server does not track versions). [http#create](https://hl7.org/fhir/R4/http.html#create)

**Q139 — D.** `Prefer: return=minimal` asks for no body; `return=representation` asks for the full resource; `return=OperationOutcome` asks for an OperationOutcome with hints and warnings. [http#ops](https://hl7.org/fhir/R4/http.html#ops)

**Q140 — A.** Servers return "an ETag header with the versionId" (a weak ETag, e.g. `W/"3141"`); the client sends it in `If-Match` for a version-aware update. [http#versioning](https://hl7.org/fhir/R4/http.html#versioning), [http#concurrency](https://hl7.org/fhir/R4/http.html#concurrency)

**Q141 — C.** Conditional read: "Servers can return 304 Not Modified where content is unchanged". Support is optional, which is why the stem says the server supports it; clients must accept either 304 or the full content. [http#cread](https://hl7.org/fhir/R4/http.html#cread)

**Q142 — B.** Update returns "200 OK ... if the resource was updated, or a 201 Created status code if the resource was created". If client-defined ids are not allowed, the answer would be 405. [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q143 — D.** A successful delete returns "200 OK if the response contains a payload, or a 204 No Content with no response payload, or a 202 Accepted". [http#delete](https://hl7.org/fhir/R4/http.html#delete)

**Q144 — A.** `Bundle.entry.search.mode` is `match | include | outcome`, "why this is in the result set". [bundle](https://hl7.org/fhir/R4/bundle.html)

**Q145 — C.** `Bundle.total` is "the total number of entries of type 'match' across all pages in the search"; included resources are not counted. [bundle](https://hl7.org/fhir/R4/bundle.html)

**Q146 — B.** "The links are opaque to the client, have no dictated structure", and "the client must use the server supplied links in order to traverse the pages". [http#paging](https://hl7.org/fhir/R4/http.html#paging)

**Q147 — D.** The server may add an OperationOutcome to a searchset; it "SHALL NOT include any issues with a fatal or error severity" and is "marked with a Bundle.entry.search.mode of outcome". [http#search](https://hl7.org/fhir/R4/http.html#search)

**Q148 — A.** vread: `GET [base]/[type]/[id]/_history/[vid]`. The history interactions (`.../_history`) return a Bundle of type `history`. [http#vread](https://hl7.org/fhir/R4/http.html#vread)

**Q149 — C.** "401 Not Authorized - authorization is required for the interaction that was attempted". 403 means the client is authenticated but not allowed. [http#Status-Codes](https://hl7.org/fhir/R4/http.html#Status-Codes), [security](https://hl7.org/fhir/R4/security.html)

**Q150 — B.** Asynchronous pattern: the kick-off returns "202 Accepted" and a "Content-Location header with a url for subsequent status requests"; the status request returns 202 while in progress and 200 OK when complete. [async](https://hl7.org/fhir/R4/async.html)
