# HL7 FHIR Foundational Implementer — Reinforcement Question Bank

**Scope:** the two weakest domains from the first attempt.

| Part | Domain | First-attempt score | Questions |
|------|--------|--------------------:|----------:|
| 1 | Resource Model and Structure | 35% | 1–64 |
| 2 | Troubleshooting and Validation | 43% | 65–100 |
| 3 | Extra practice: use cases, implementation guides, search, API responses | mixed | 101–150 |

**Format:** same as the real exam — multiple choice, one best answer, closed book, FHIR R4.
The real exam has 100 questions in 3 hours (1.8 min per question) and a 60% passing grade.
To simulate it, do all 100 questions in one sitting with a 3-hour timer.

**Answers:** in [question_bank_answers.md](question_bank_answers.md), with a rationale and the R4 spec page for each one.

---

# Part 1 — Resource Model and Structure

## 1A. Select resources based on a use case

**Q1.** A physician orders a complete blood count for a patient. Which resource represents the order itself?

- A. DiagnosticReport
- B. Observation
- C. ServiceRequest
- D. Task

**Q2.** During a medication reconciliation interview, a patient says they take over-the-counter ibuprofen every day. No prescription exists. Which resource best records this?

- A. MedicationRequest
- B. MedicationAdministration
- C. MedicationDispense
- D. MedicationStatement

**Q3.** A nurse records that 500 mg of amoxicillin was given to an inpatient at 08:00. Which resource records this event?

- A. MedicationAdministration
- B. MedicationStatement
- C. MedicationRequest
- D. Procedure

**Q4.** A laboratory sends a hematology panel. The message must group the individual results, carry the pathologist's overall conclusion, and include the formatted report as a PDF. Which resource does this?

- A. Composition
- B. DiagnosticReport
- C. DocumentReference
- D. Observation

**Q5.** A system must record that a Patient resource was created from an external HL7 v2 feed, which integration engine transformed it, and when, so that consumers can assess the authenticity and reliability of the record. Which resource is intended for this?

- A. AuditEvent
- B. MessageHeader
- C. Task
- D. Provenance

**Q6.** A security officer needs a log entry each time a user views a patient's chart. Which resource is intended for this?

- A. AuditEvent
- B. Provenance
- C. Encounter
- D. Communication

**Q7.** A laboratory needs to track the fulfilment of a ServiceRequest: who the work is assigned to and whether it has been accepted, is in progress, or is completed. Which resource should it use?

- A. A second ServiceRequest
- B. Procedure
- C. Task
- D. Appointment

**Q8.** Dr. Silva works as a cardiologist at Hospital A and as a general practitioner at Clinic B. Where should the specialty, organization and location of each of these engagements be recorded?

- A. Practitioner.qualification
- B. PractitionerRole
- C. Organization.contact
- D. CareTeam

**Q9.** A clinician records that the patient's father had a myocardial infarction at age 52. Which resource is the best fit?

- A. Condition, with the father as subject
- B. RelatedPerson
- C. Observation
- D. FamilyMemberHistory

**Q10.** The mother of a pediatric patient measures the child's temperature at home. She is neither a patient nor a healthcare professional, and she must be referenced as the performer of the Observation. Which resource represents her?

- A. Patient.contact
- B. Practitioner
- C. RelatedPerson
- D. Person

**Q11.** A scheduling application must publish the individual 30-minute intervals that can be booked with a clinician. Which resource represents each bookable interval?

- A. Slot
- B. Schedule
- C. Appointment
- D. Encounter

**Q12.** A hospital stores scanned discharge summaries as PDF files. It needs to index them with metadata (patient, type, author, date) so that other systems can discover and retrieve them. Which resource should be used?

- A. Binary
- B. Composition
- C. Media
- D. DocumentReference

**Q13.** Which pair correctly matches a "request" resource with an "event" resource that records its fulfilment (request → event)?

- A. DiagnosticReport → ServiceRequest
- B. MedicationRequest → MedicationDispense
- C. Appointment → Slot
- D. Observation → Task

## 1B. Elements, cardinality and flags

**Q14.** A resource definition shows the row `identifier  Σ  0..*  Identifier`. Which statement is correct?

- A. The element is mandatory and may repeat
- B. The element is optional, may repeat, and is part of the summary set
- C. The element is optional, may occur at most once, and is a modifier
- D. The element must be supported by all implementations

**Q15.** In a resource definition table, what does the flag `?!` next to an element mean?

- A. The element is deprecated
- B. The element must be supported
- C. The element is a modifier element: its value can change the meaning of the resource or of other elements
- D. The element is affected by an invariant

**Q16.** Which of the following Patient elements is a modifier element?

- A. Patient.name
- B. Patient.birthDate
- C. Patient.gender
- D. Patient.active

**Q17.** An application receives a resource that contains a `modifierExtension` it does not recognize, on data that it processes. Which behavior is acceptable under the specification?

- A. Ignore the modifier extension silently and process the rest of the data normally
- B. Reject the instance, or otherwise make sure the data is not used without the extension being reviewed or a warning being carried with it
- C. Move the content to a regular `extension` and store the resource
- D. Delete the modifier extension and store the rest of the resource

**Q18.** What does the base FHIR specification say about "must support" (`mustSupport`)?

- A. Elements with cardinality 1..1 in base resources are flagged mustSupport
- B. It means the element must always be present in an instance
- C. No element in the base specification is flagged mustSupport; a profile that sets the flag must make clear what kind of "support" is required
- D. It means that receivers must reject instances in which the element is absent

**Q19.** Which elements must be present in every valid Observation instance, according to the base R4 resource?

- A. status and code
- B. status, code and subject
- C. code and value[x]
- D. status, code, subject and effective[x]

**Q20.** An Observation instance contains both `valueQuantity` and `valueString`. Which statement is correct?

- A. It is valid; value[x] may repeat
- B. It is valid only if both carry the same information
- C. It is invalid; valueString must be moved to Observation.note
- D. It is invalid; a choice element (value[x]) can appear only once, with a single data type

**Q21.** A patient is known to be deceased, but the date of death is unknown. Which JSON fragment correctly records this in a Patient resource?

- A. `"deceased": true`
- B. `"deceasedBoolean": true`
- C. `"deceasedDateTime": "unknown"`
- D. `"active": false`

**Q22.** A laboratory could not produce a result because the specimen was unsatisfactory. How should the Observation be populated?

- A. Omit value[x] and populate dataAbsentReason
- B. Populate valueString with "N/A" and populate dataAbsentReason
- C. Populate valueQuantity with 0 and populate dataAbsentReason
- D. Omit Observation.code

**Q23.** A blood pressure measurement has a systolic and a diastolic value. What is the standard way to represent both in a single Observation?

- A. Two value[x] elements in the same Observation
- B. Two Observation.component elements, each with its own code and value[x]
- C. Two entries in Observation.category
- D. A valueString such as "120/80"

**Q24.** Which change is NOT allowed when a profile constrains a base resource?

- A. Patient.identifier from 0..* to 1..*
- B. Patient.name from 0..* to 1..1
- C. Observation.status from 1..1 to 0..1
- D. Patient.birthDate from 0..1 to 0..0

**Q25.** Which of the following is a valid value for the `id` element of a resource (data type `id`)?

- A. `patient_001`
- B. `MRN#12345`
- C. `a7b3.c-9`
- D. A string of 80 letters

**Q26.** Which of the following is NOT a valid `dateTime` value?

- A. `2026`
- B. `2026-11`
- C. `2026-11-12T17:31:31-07:00`
- D. `2026-11-12T17:31:31`

**Q27.** A hospital must store the medical record number (MRN) it assigns to each patient. Where does it belong?

- A. Patient.id, because it uniquely identifies the patient
- B. Patient.identifier, with a system identifying the hospital's MRN namespace and the MRN as value
- C. Patient.meta.tag
- D. Patient.text

**Q28.** Which statement about `Observation.component` is correct?

- A. It is a reusable complex data type that can be used in any resource
- B. It is a contained resource
- C. It is a Reference to another Observation
- D. It is a BackboneElement defined inside the Observation resource, and it can carry both `extension` and `modifierExtension`

**Q29.** In a Quantity, which element indicates that the real value is, for example, less than the stated value?

- A. Quantity.code
- B. Quantity.comparator
- C. Quantity.unit
- D. Quantity.system

**Q30.** Which statement about a resource's logical id (`Resource.id`) and its business identifiers (`identifier`) is correct?

- A. The logical id identifies the resource on a given server and may differ when the resource is copied to another server; business identifiers stay with the real-world entity
- B. Both are assigned by the server and change on every update
- C. The logical id is a business identifier assigned by the organization, and identifier is assigned by the server
- D. A resource may have several logical ids, but only one identifier

## 1C. Terminology for an element

**Q31.** `Patient.gender` has data type `code` with a required binding to AdministrativeGender. Which JSON fragment is correct?

- A. `"gender": "F"`
- B. `"gender": { "coding": [ { "code": "female" } ] }`
- C. `"gender": "female"`
- D. `"gender": { "system": "http://hl7.org/fhir/administrative-gender", "code": "female" }`

**Q32.** An element must be able to carry a concept expressed with several codes from different code systems (for example SNOMED CT and a local code), plus the original free text. Which data type is designed for this?

- A. code
- B. Coding
- C. string
- D. CodeableConcept

**Q33.** An element of type CodeableConcept has a **required** binding to a value set. The sender has only free text for the concept. Which statement is correct?

- A. The instance is conformant if CodeableConcept.text is populated
- B. The instance is not conformant: at least one Coding with a code from the value set must be present; text is not an acceptable substitute
- C. The instance is conformant if the text matches the display of a code in the value set
- D. The instance is conformant if a data-absent-reason extension is added

**Q34.** An element has an **extensible** binding. The value set contains a code that applies to the concept being sent, but the sender sends only its own local code. Which statement is correct?

- A. Conformant, because extensible bindings allow any code
- B. Conformant, as long as the local code system is identified by a URI
- C. Not conformant: when a code in the value set applies, it must be used (other codings may be added alongside it)
- D. Not conformant, because local codes can never be used with an extensible binding

**Q35.** An element has an **extensible** binding. After review, no code in the value set covers the concept that must be communicated. What may the sender do?

- A. Use an alternate code from outside the value set, or text alone if no code at all is available
- B. Nothing; the element must be omitted
- C. Use the closest code in the value set, even though it does not apply
- D. Add the code to the value set and then send it

**Q36.** `Observation.code` has an **example** binding to LOINC codes. What does this mean?

- A. LOINC codes must be used whenever one applies
- B. LOINC codes are recommended, and other codes require a documented justification
- C. Only the listed LOINC codes are valid
- D. The value set only illustrates the kind of codes intended; instances are not expected to draw from it

**Q37.** Which is the correct `system` URI for LOINC in a Coding?

- A. `http://loinc.org`
- B. `https://www.loinc.org/codes`
- C. `http://hl7.org/fhir/sid/loinc`
- D. `LOINC`

**Q38.** A cardiology registry wants to restrict `Condition.code` to a list of 40 SNOMED CT codes. Which resource defines this list of selected codes?

- A. CodeSystem
- B. ValueSet
- C. ConceptMap
- D. NamingSystem

**Q39.** A laboratory must publish how its local test codes correspond to LOINC codes. Which resource is designed for this?

- A. ValueSet
- B. CodeSystem
- C. ConceptMap
- D. StructureDefinition

**Q40.** Which JSON fragment best represents a computable body weight of 72.5 kg in an Observation?

- A. `"valueQuantity": 72.5`
- B. `"valueString": "72.5 kg"`
- C. `"valueQuantity": { "value": "72.5", "unit": "kg" }`
- D. `"valueQuantity": { "value": 72.5, "unit": "kg", "system": "http://unitsofmeasure.org", "code": "kg" }`

## 1D. Reference mechanisms

**Q41.** A receiving system knows only the patient's national identifier. It has no URL at which a Patient resource can be resolved. How should it populate `Observation.subject`?

- A. Leave Observation.subject empty
- B. Use Reference.identifier (a logical reference) with the identifier's system and value
- C. Put the identifier value in Reference.reference
- D. Put the identifier in Observation.identifier

**Q42.** When is it appropriate to use a contained resource?

- A. Whenever the referenced resource is small, to save a round trip
- B. When the target resource is stored on a different server
- C. When the referenced content has no independent identity and cannot be identified outside the containing resource
- D. Whenever the target of the reference must be versioned

**Q43.** A MedicationRequest contains a Medication resource with `"id": "med1"` in its `contained` array. How does `medicationReference` point to it?

- A. `"reference": "Medication/med1"`
- B. `"reference": "contained/med1"`
- C. `"reference": "urn:uuid:med1"`
- D. `"reference": "#med1"`

**Q44.** Which statement about contained resources is correct?

- A. A contained resource may itself contain other resources
- B. A contained resource must have meta.lastUpdated
- C. A contained resource must be referenced from elsewhere in the containing resource, or must refer to the containing resource
- D. A contained resource can be read directly at [base]/[type]/[id]

**Q45.** An Observation has `"subject": { "reference": "Practitioner/77" }`. Which statement is correct for the base R4 Observation?

- A. Valid, because a Reference can point to any resource type
- B. Invalid, because Observation.subject allows only Patient, Group, Device or Location
- C. Valid, if Reference.type is set to "Practitioner"
- D. Invalid, because the reference must be an absolute URL

## 1E. Search capability

**Q46.** Which request finds the patient with MRN 12345 issued by a specific hospital?

- A. `GET [base]/Patient?_id=12345`
- B. `GET [base]/Patient/12345`
- C. `GET [base]/Patient?identifier=http://hospital.example.org/mrn|12345`
- D. `GET [base]/Patient?identifier=http://hospital.example.org/mrn&value=12345`

**Q47.** Which of these search parameters is defined for all resource types?

- A. `_lastUpdated`
- B. `birthdate`
- C. `code`
- D. `patient`

**Q48.** Which request returns the heart rate observations (LOINC 8867-4) of patient 123?

- A. `GET [base]/Observation?patient=123,code=http://loinc.org|8867-4`
- B. `GET [base]/Observation?patient=123|8867-4`
- C. `GET [base]/Patient/123?code=http://loinc.org|8867-4`
- D. `GET [base]/Observation?patient=123&code=http://loinc.org|8867-4`

**Q49.** Which request returns patients whose family name is Silva OR Souza?

- A. `GET [base]/Patient?family=Silva&family=Souza`
- B. `GET [base]/Patient?family=Silva,Souza`
- C. `GET [base]/Patient?family=Silva|Souza`
- D. `GET [base]/Patient?family=Silva+Souza`

**Q50.** Which request returns patients who have both "Ana" AND "Maria" as given names?

- A. `GET [base]/Patient?given=Ana,Maria`
- B. `GET [base]/Patient?given=Ana|Maria`
- C. `GET [base]/Patient?given=Ana&given=Maria`
- D. `GET [base]/Patient?given:and=Ana,Maria`

**Q51.** Which request returns patients born on or after 1 January 2000?

- A. `GET [base]/Patient?birthdate=ge2000-01-01`
- B. `GET [base]/Patient?birthdate>=2000-01-01`
- C. `GET [base]/Patient?birthdate=2000-01-01:ge`
- D. `GET [base]/Patient?birthdate:after=2000-01-01`

**Q52.** A client sends `GET [base]/Patient?family=son` with no modifier. Which family names match under the default string search behavior?

- A. Only "son" in exactly that case
- B. "Johnson" and "Son"
- C. "Johnson", "Son" and "Sonnenberg"
- D. "Son" and "Sonnenberg"

**Q53.** Which request returns the Observations whose subject is a Patient named "peter"?

- A. `GET [base]/Observation?subject=peter`
- B. `GET [base]/Observation?subject:Patient.name=peter`
- C. `GET [base]/Observation?_has:Patient:name=peter`
- D. `GET [base]/Observation?patient-name=peter`

**Q54.** Which request returns the Patients that have at least one Observation with code 1234-5?

- A. `GET [base]/Patient?Observation.code=1234-5`
- B. `GET [base]/Patient?_include=Observation:code:1234-5`
- C. `GET [base]/Patient?_has:Observation:patient:code=1234-5`
- D. `GET [base]/Patient?_revinclude=Observation:code=1234-5`

**Q55.** A client wants a single response containing the MedicationRequests it searched for plus the Patient resources they reference. Which request does this?

- A. `GET [base]/MedicationRequest?_revinclude=Patient:medicationrequest`
- B. `GET [base]/MedicationRequest?_contained=Patient`
- C. `GET [base]/MedicationRequest?_elements=patient`
- D. `GET [base]/MedicationRequest?_include=MedicationRequest:patient`

**Q56.** A client wants patient 123 together with all Provenance resources that point to that patient. Which request does this?

- A. `GET [base]/Patient?_id=123&_revinclude=Provenance:target`
- B. `GET [base]/Patient?_id=123&_include=Provenance:target`
- C. `GET [base]/Patient?_id=123&_include=Patient:provenance`
- D. `GET [base]/Provenance?_revinclude=Patient:123`

**Q57.** Where can a client find out which search parameters a specific server supports for the Observation resource?

- A. In the server's StructureDefinition for Observation
- B. In the server's CapabilityStatement, under rest.resource.searchParam
- C. In the `self` link of any Bundle
- D. In Observation.meta of any instance

**Q58.** A client needs all the information related to patient 123 (the patient record) in a single call. Which request fits?

- A. `GET [base]/Patient/123?_summary=false`
- B. `GET [base]/Patient/123/_history`
- C. `GET [base]/Patient/123/$everything`
- D. `GET [base]/Patient?_id=123&_include=*`

**Q59.** A client needs only the most recent laboratory result for each test code of patient 123. Which request fits?

- A. `GET [base]/Observation?patient=123&category=laboratory&_count=1`
- B. `GET [base]/Observation/$lastn?patient=123&category=laboratory`
- C. `GET [base]/Observation?patient=123&_summary=count`
- D. `GET [base]/Observation/$everything?patient=123`

**Q60.** Which request returns the Observations for a glucose code whose value is greater than 180 mg/dL?

- A. `GET [base]/Observation?code=http://loinc.org|2339-0&value-quantity=gt180|http://unitsofmeasure.org|mg/dL`
- B. `GET [base]/Observation?code=http://loinc.org|2339-0&value-quantity>180 mg/dL`
- C. `GET [base]/Observation?code=http://loinc.org|2339-0&value=180:gt`
- D. `GET [base]/Observation?code=http://loinc.org|2339-0&value-quantity=180|mg/dL|gt`

## 1F. Extensions

**Q61.** A project must record a patient's place of birth. The Patient resource has no element for it. What should the implementer do first?

- A. Put the place of birth in Patient.address with use = "old"
- B. Define a new local extension immediately
- C. Put the place of birth in Patient.text only
- D. Look for an existing extension in the FHIR standard extensions, relevant implementation guides and registries

**Q62.** Which statement about the structure of an Extension is correct?

- A. url is optional when the extension is defined in the same implementation guide
- B. It must have a url, and either a value[x] or nested extensions, but not both
- C. It must have a url, a value[x] and at least one nested extension
- D. It may have several value[x] elements of different types

**Q63.** In JSON, how is an extension attached to the primitive element `birthDate`?

- A. `"birthDate": { "value": "1970-03-30", "extension": [ ... ] }`
- B. `"birthDate.extension": [ ... ]`
- C. `"_birthDate": { "extension": [ ... ] }` alongside `"birthDate": "1970-03-30"`
- D. Primitive elements cannot have extensions

**Q64.** The standard extension `http://hl7.org/fhir/StructureDefinition/patient-birthPlace` has a value of type Address. Which fragment is a correct instance of it?

- A. `{ "url": "http://hl7.org/fhir/StructureDefinition/patient-birthPlace", "valueAddress": { "city": "Recife", "country": "BR" } }`
- B. `{ "url": "http://hl7.org/fhir/StructureDefinition/patient-birthPlace", "value": { "city": "Recife", "country": "BR" } }`
- C. `{ "valueAddress": { "city": "Recife", "country": "BR" } }`
- D. `{ "url": "patient-birthPlace", "valueString": "Recife, BR" }`

---

# Part 2 — Troubleshooting and Validation

## 2A. Troubleshoot validation errors

**Q65.** A validator rejects this Patient. What is the corrective action?

```json
{
  "resourceType": "Patient",
  "name": { "family": "Silva", "given": ["Ana"] }
}
```

- A. Rename `name` to `names`
- B. Wrap the value of `name` in an array, because the element can repeat
- C. Change `given` from an array to a string
- D. Add `"use": "official"` to the name

**Q66.** A validator reports an error on this fragment of a Patient: `"active": "true"`. What is wrong?

- A. `active` is not an element of Patient
- B. The value must be `"yes"` or `"no"`
- C. A boolean must be a JSON boolean (`true`), not a quoted string
- D. `active` must be an array

**Q67.** A validator reports an error on `"birthDate": "12/11/1990"` for a patient born on 12 November 1990. What is the correct value?

- A. `"1990-11-12"`
- B. `"12-11-1990"`
- C. `"1990/11/12"`
- D. `"1990-11-12T00:00:00"`

**Q68.** A validator reports that the value "M" for `Patient.gender` is not in the required value set. What is the corrective action?

- A. Add an extension with the original value and leave "M" in place
- B. Change the binding strength to extensible
- C. Wrap the value in a CodeableConcept
- D. Replace the value with `male`, a code from the AdministrativeGender value set

**Q69.** A validator reports: "Observation.status: minimum required = 1, but only found 0". What is the corrective action?

- A. Remove Observation.code
- B. Add a `status` element with a valid code such as `final`
- C. Add `"status": []`
- D. No action; this message is a warning

**Q70.** A server rejects this XML. What is wrong?

```xml
<Patient xmlns="http://hl7.org/fhir">
  <birthDate>1990-11-12</birthDate>
</Patient>
```

- A. The namespace is wrong
- B. birthDate is not allowed without name
- C. The value of a primitive must be in the `value` attribute: `<birthDate value="1990-11-12"/>`
- D. The date must include a time zone

**Q71.** An OperationOutcome issue contains `"expression": ["Patient.identifier[1].system"]`. Where is the problem?

- A. In the system of the first identifier
- B. In the system of the second identifier
- C. In every identifier that has a system
- D. In the identifier whose value is "1"

**Q72.** Which element of `OperationOutcome.issue` is the current (non-deprecated) way to indicate where in the resource the issue occurred, using FHIRPath?

- A. issue.location
- B. issue.diagnostics
- C. issue.details
- D. issue.expression

**Q73.** A validation result contains a single issue. It has the best-practice guideline "A resource should have narrative for robust management" (dom-6), reported with severity `warning`. What does this mean?

- A. The resource is invalid and must be corrected before it is sent
- B. The validation could not be performed
- C. The resource is valid; adding narrative is recommended but not required
- D. The server will delete the resource

**Q74.** Which issue severities indicate that the action (for example, a validation or a create) failed?

- A. fatal and error
- B. error and warning
- C. warning and information
- D. Only fatal

**Q75.** A validator reports a **warning** that a coding is not in the value set of an element with an **extensible** binding. What is the appropriate response?

- A. Ignore it; extensible bindings place no obligations on the sender
- B. Review it: if a code in the value set applies to the concept, it must be used; if none applies, the alternate code is acceptable
- C. Treat it as fatal; the resource can never be accepted
- D. Remove the element

**Q76.** A validator reports an error on this fragment. What is the corrective action?

```json
"extension": [ { "valueString": "Recife" } ]
```

- A. Rename valueString to value
- B. Move the extension into `modifierExtension`
- C. Replace the array with a single object
- D. Add the `url` that identifies the extension's definition

**Q77.** A validator reports an error on `"telecom": []` in a Patient. Why?

- A. telecom is mandatory and must have at least one entry
- B. In FHIR JSON, arrays and objects are never empty; the property must be omitted when there is no value
- C. telecom must be an object, not an array
- D. The array must contain `null`

**Q78.** An Observation has `valueQuantity` and also `dataAbsentReason`. The OperationOutcome contains an issue with `"severity": "error"` and `"code": "invariant"`. What happened and what should be done?

- A. A terminology binding failed; change the unit code
- B. A cardinality rule failed; add a second value
- C. A constraint (invariant) of the resource was violated; remove dataAbsentReason, or remove the value if it is really absent
- D. Nothing; invariant issues are informational

**Q79.** A Patient instance is valid against the base Patient resource, but validation against a profile reports "Patient.identifier: minimum required = 1, but only found 0". What does this mean?

- A. The base specification requires an identifier
- B. The profile is wrong, because a profile cannot make an optional element mandatory
- C. The validator is misconfigured
- D. The profile constrains identifier to at least 1; add an identifier to conform to the profile

## 2B. Troubleshoot REST API server errors

**Q80.** A client sends `POST [base]/Patient` with a body that is not well-formed JSON. Which status code should it expect?

- A. 400 Bad Request
- B. 404 Not Found
- C. 409 Conflict
- D. 422 Unprocessable Entity

**Q81.** A client sends a well-formed, structurally valid Patient, but the server rejects it because it violates a profile that the server requires. Which status code matches this situation?

- A. 400 Bad Request
- B. 412 Precondition Failed
- C. 422 Unprocessable Entity
- D. 415 Unsupported Media Type

**Q82.** `GET [base]/Patient/123` returns 410 Gone. What does this mean?

- A. The resource never existed
- B. The resource was deleted
- C. The client is not authorized
- D. The server is temporarily unavailable

**Q83.** A client sends `PUT [base]/Patient/123` with a body containing `"id": "456"`. What should it expect?

- A. 200 OK; the server uses the id from the URL
- B. 201 Created; a new resource 456 is created
- C. 409 Conflict
- D. 400 Bad Request

**Q84.** A client sends `PUT [base]/Patient/123` with the header `If-Match: W/"3"`. The current version on the server is 4. What does the server return?

- A. 412 Precondition Failed
- B. 200 OK
- C. 404 Not Found
- D. 422 Unprocessable Entity

**Q85.** A client sends a conditional create with `If-None-Exist: identifier=http://hospital.example.org/mrn|12345`. Two existing patients match the criteria. What does the server return?

- A. 201 Created
- B. 200 OK, with nothing created
- C. 412 Precondition Failed
- D. 404 Not Found

**Q86.** A client that authenticated successfully receives 403 Forbidden when it tries to create an Observation. What is the most likely cause?

- A. The Observation is not well-formed
- B. The client is not authorized to perform this action, for example it lacks the required permission or scope
- C. The server does not support the Observation resource type
- D. The base URL is wrong

**Q87.** `GET [base]/Patient?family=Zzyzx` returns 200 OK with a Bundle of type `searchset` and no entries. What does this mean?

- A. The server failed to execute the search
- B. The search parameter is not supported
- C. The client must retry with POST
- D. The search executed successfully and no resources matched

**Q88.** A client searches `GET [base]/Observation?patient=123&foo=bar` and receives observations that look unfiltered by `foo`. How can it confirm which parameters the server actually used, and how can it ask for an error instead?

- A. Check Bundle.total; resend with `_strict=true`
- B. Check the `self` link of the Bundle; resend with the header `Prefer: handling=strict`
- C. Check Bundle.meta.tag; resend with `If-Match: *`
- D. Check the `next` link of the Bundle; resend with `Prefer: return=minimal`

**Q89.** A client sends `DELETE [base]/Patient/123` and receives 405 Method Not Allowed. What should it check?

- A. Whether the resource has already been deleted
- B. Whether the If-Match header was sent
- C. Whether the server's CapabilityStatement lists the `delete` interaction for Patient; the server may not allow deleting this resource type
- D. Whether the Patient has narrative

**Q90.** A server refuses to delete Patient/123 because other resources still reference it (referential integrity). Which status code should the client expect?

- A. 404 Not Found
- B. 410 Gone
- C. 422 Unprocessable Entity
- D. 409 Conflict

**Q91.** How does a client retrieve a server's CapabilityStatement?

- A. `GET [base]/metadata`
- B. `GET [base]/CapabilityStatement/$current`
- C. `GET [base]/$capabilities`
- D. `OPTIONS [base]/Patient`

**Q92.** A client posts a Bundle of type `transaction` with five entries. One entry fails validation. What is the result?

- A. Four entries are committed and one is reported as failed
- B. Entries are committed up to the failing one
- C. The whole transaction fails and nothing is committed
- D. The server converts the Bundle into a batch

**Q93.** A client posts a Bundle of type `batch` with five entries. One entry fails. How does the client find out which one?

- A. The whole batch is rejected with a single 400
- B. By reading entry.response.status (and any outcome) of each entry in the batch-response Bundle
- C. By reading Bundle.total
- D. By calling `GET [base]/_history`

**Q94.** A client sends `POST [base]/Patients` with a valid Patient resource and receives 404 Not Found. What is the most likely cause?

- A. The patient does not exist yet
- B. The client is not authenticated
- C. The resource failed profile validation
- D. The URL is wrong: the resource type in the path must be `Patient`

**Q95.** A server supports only JSON. A client posts a resource with `Content-Type: application/fhir+xml`. Which status code is appropriate?

- A. 406 Not Acceptable
- B. 415 Unsupported Media Type
- C. 422 Unprocessable Entity
- D. 404 Not Found

## 2C. Apply profile rules to validate a resource instance

**Q96.** A client wants a server to check a Patient resource without storing it. Which request does this?

- A. `POST [base]/Patient?_validate=true`
- B. `PUT [base]/Patient/$check`
- C. `POST [base]/Patient/$validate`
- D. `GET [base]/Patient/$validate`

**Q97.** A client wants a server to validate a Patient against a specific profile. Which request does this?

- A. `POST [base]/Patient/$validate?profile=http://example.org/fhir/StructureDefinition/my-patient`
- B. `POST [base]/Patient/$validate?_profile=my-patient`
- C. `POST [base]/StructureDefinition/my-patient/$validate`
- D. `POST [base]/Patient?_profile=http://example.org/fhir/StructureDefinition/my-patient`

**Q98.** A `$validate` call returns HTTP 200 OK with an OperationOutcome that contains two issues with severity `error`. How should this be interpreted?

- A. The resource is valid, because the status is 200
- B. The validation could not be performed
- C. The resource was stored, with warnings
- D. The validation was performed and the resource is not valid; the errors must be corrected

**Q99.** A team must check instances against a profile that includes terminology bindings and slicing. Which validation method is the most capable for this?

- A. XML Schema
- B. The FHIR Validator (or a server's $validate operation with the profile loaded)
- C. A JSON well-formedness check
- D. XML Schema plus Schematron

**Q100.** A resource lists a profile URL in `meta.profile`. What does this mean?

- A. The server has already validated the resource against that profile
- B. The resource is exempt from base validation
- C. The resource claims to conform to that profile; the claim can be checked by validating against it
- D. The profile replaces the base resource definition, so base rules no longer apply

---

# Part 3 — Extra practice: use cases, implementation guides, search, API responses

## 3A. Use cases

**Q101.** A hospital must send a discharge summary as a single package that is attested by the author, can be signed, is immutable, and has a fixed presentation. Which exchange paradigm fits?

- A. RESTful API
- B. Messaging
- C. Documents
- D. Subscription

**Q102.** When a patient is admitted, the admission system must send an event notification to a destination application. The content carries a header that identifies the event, the source and the destination, and a response is expected. Which exchange paradigm fits?

- A. Messaging
- B. Documents
- C. A Bundle of type `collection`
- D. Bulk export

**Q103.** An application wants the server to push a notification to it whenever a new Observation that matches certain search criteria is created, so that it does not have to poll. What should it use?

- A. A `history` interaction repeated every minute
- B. A Bundle of type `batch`
- C. A conditional read
- D. A Subscription resource with the criteria and a channel such as `rest-hook`

**Q104.** An analytics platform must extract the data of all patients of a large population from a FHIR server. The request will take a long time to process. Which approach fits?

- A. One `GET [base]/Patient/[id]/$everything` for each patient, in a transaction
- B. A bulk `$export` using the asynchronous request pattern
- C. A document Bundle with one Composition per patient
- D. A search with `_count=1000000`

**Q105.** A mobile application needs to read and update individual resources on demand, one at a time, with simple create, read, update and delete interactions. Which exchange paradigm fits?

- A. RESTful API
- B. Documents
- C. Messaging
- D. Database / persistent storage

**Q106.** A clinic has taken responsibility for a patient's diabetes care for two years, and many visits have occurred in that period. Which resource groups these visits under the clinic's ongoing responsibility for that problem?

- A. Encounter
- B. CarePlan
- C. Appointment
- D. EpisodeOfCare

**Q107.** A patient completes an intake form on a tablet. Which resource stores the answers that the patient gave?

- A. Questionnaire
- B. QuestionnaireResponse
- C. Observation
- D. DocumentReference

**Q108.** A patient states that their data must not be disclosed to researchers. Which resource records this choice?

- A. Provenance
- B. AuditEvent
- C. Consent
- D. Flag

**Q109.** A billing system must record the insurance plan that may pay for a patient's care. Which resource represents it?

- A. Coverage
- B. Claim
- C. Account
- D. Organization

**Q110.** During a hospital stay a patient receives a wrong medication dose and suffers an injury. Which resource records this occurrence?

- A. AllergyIntolerance
- B. Condition
- C. DetectedIssue
- D. AdverseEvent

**Q111.** At triage a patient reports a headache. It resolves the same day and needs no long-term management or tracking. According to the specification's guidance, which resource should record this symptom?

- A. Condition
- B. Observation
- C. AdverseEvent
- D. Goal

**Q112.** A clinic books a visit for next week, and the visit later takes place. Which resource holds the information about the actual visit?

- A. Appointment
- B. Slot
- C. Encounter
- D. Schedule

**Q113.** A single request must create a Patient and an Encounter that references that Patient. If either one fails, neither may be stored. What should the client send?

- A. A Bundle of type `batch`
- B. A Bundle of type `transaction`, with the Encounter referencing the Patient entry's `fullUrl`
- C. A Bundle of type `collection`
- D. Two POST requests with `If-None-Exist` headers

**Q114.** A care team records the objective "HbA1c below 7% within six months" for a patient. Which resource represents this intended objective?

- A. Goal
- B. CarePlan
- C. Observation
- D. ServiceRequest

## 3B. Implementation guides

**Q115.** An implementer wants to find out which published implementation guides exist for a topic such as "genomics". Where should they look first?

- A. The Implementation Guide Registry at fhir.org (and the FHIR package registry at registry.fhir.org)
- B. The `[base]/metadata` endpoint of a public test server
- C. The data types page of the R4 specification
- D. The `$expand` operation of a terminology server

**Q116.** A developer in the United States is building an API through which patients' data is accessed. They need the guide that defines the minimum constraints on FHIR resources and the minimum RESTful interactions for accessing patient data in the US realm. Which implementation guide is it?

- A. mCODE
- B. IHE MHD
- C. US Core
- D. SMART App Launch

**Q117.** An application that is launched from inside an EHR must obtain authorization to access the EHR's FHIR API, using patterns based on OAuth 2.0. Which implementation guide defines this?

- A. US Core
- B. IHE MHD
- C. mCODE
- D. SMART App Launch

**Q118.** Several organizations share health documents through an XDS-based infrastructure. They want one standardized FHIR interface to provide, find and retrieve those documents. Which implementation guide addresses this?

- A. SMART App Launch
- B. IHE MHD (Mobile access to Health Documents)
- C. mCODE
- D. US Core

**Q119.** A US cancer center wants a core set of structured data elements for oncology records. Which implementation guide addresses this?

- A. IHE MHD
- B. SMART App Launch
- C. mCODE
- D. The R4 Vital Signs profiles

**Q120.** In an implementation guide such as US Core, where is the list of the profiles that the guide defines?

- A. Under "FHIR Artifacts", on the "Profiles and Extensions" page
- B. On the "Downloads" page only
- C. In the "Version History"
- D. In the resource list of the base FHIR specification

**Q121.** A developer must find out which RESTful interactions and search parameters a server has to support in order to conform to an implementation guide. Where is this defined?

- A. On the guide's Terminology page
- B. In the guide's examples
- C. In the guide's change log
- D. In the guide's Capability Statements

**Q122.** Which statement about the FHIR R4 Blood Pressure profile (`http://hl7.org/fhir/StructureDefinition/bp`) is correct?

- A. Systolic and diastolic values are two separate Observations with no panel code
- B. Observation.code is LOINC 85354-9 (blood pressure panel), and systolic (8480-6) and diastolic (8462-4) are components with unit mm[Hg]
- C. The result is sent as valueString, for example "120/80 mmHg"
- D. Observation.code is LOINC 8867-4, with two valueQuantity elements

**Q123.** An Observation is valid against the base resource and claims conformance to the R4 Vital Signs profile (`http://hl7.org/fhir/StructureDefinition/vitalsigns`). It has no `subject` and no `effective[x]`. What is the result?

- A. It conforms, because both elements are optional in the base resource
- B. It conforms, as long as the category is `vital-signs`
- C. It does not conform: the profile requires a Patient in subject and an effectiveDateTime or effectivePeriod
- D. It conforms, because a profile cannot make an optional element mandatory

**Q124.** Three implementation guides look suitable for a laboratory result exchange project. How should the implementer choose among them?

- A. Take the one that was published most recently
- B. Examine each guide and read its scope, use cases and interactions to determine whether it is appropriate for the project
- C. Take the one that has the most profiles
- D. Take any of them, because all R4 implementation guides are interchangeable

## 3C. Search

**Q125.** Which request uses the Patient compartment to return the heart rate observations of patient 23?

- A. `GET [base]/Observation/Patient/23?code=http://loinc.org|8867-4`
- B. `GET [base]/Patient/23?_type=Observation&code=http://loinc.org|8867-4`
- C. `GET [base]/Patient/23/$Observation?code=http://loinc.org|8867-4`
- D. `GET [base]/Patient/23/Observation?code=http://loinc.org|8867-4`

**Q126.** Which request returns blood pressure Observations whose diastolic component (LOINC 8462-4) is below 60, making sure that the code and the value belong to the same component?

- A. `GET [base]/Observation?component-code-value-quantity=http://loinc.org|8462-4$lt60`
- B. `GET [base]/Observation?component-code=http://loinc.org|8462-4&value-quantity=lt60`
- C. `GET [base]/Observation?component-code-value-quantity=http://loinc.org|8462-4,lt60`
- D. `GET [base]/Observation?component-code-value-quantity=http://loinc.org|8462-4:lt60`

**Q127.** Which request returns the Encounters that occurred between 1 January 2026 and 31 January 2026?

- A. `GET [base]/Encounter?date=2026-01-01,2026-01-31`
- B. `GET [base]/Encounter?date=ge2026-01-01&date=le2026-01-31`
- C. `GET [base]/Encounter?date=ge2026-01-01,le2026-01-31`
- D. `GET [base]/Encounter?date=2026-01-01-2026-01-31`

**Q128.** What does `GET [base]/Patient?birthdate=1990` return?

- A. Only patients born on 1 January 1990
- B. An error, because a full date is required
- C. Patients born at any time during 1990
- D. Patients born in or after 1990

**Q129.** What does `GET [base]/Patient?gender:not=male` return?

- A. Only patients whose gender is `female`
- B. Only patients whose gender is `female`, `other` or `unknown`
- C. Only patients that have no gender recorded
- D. Patients whose gender is not `male`, including patients that have no gender recorded

**Q130.** Which request returns the patients that have no gender recorded?

- A. `GET [base]/Patient?gender:missing=true`
- B. `GET [base]/Patient?gender=null`
- C. `GET [base]/Patient?gender:not=*`
- D. `GET [base]/Patient?gender=`

**Q131.** Which request returns the Observations of patient 23 with the most recent first, ten per page?

- A. `GET [base]/Observation?patient=23&_sort=date:desc&_count=10`
- B. `GET [base]/Observation?patient=23&_sort=-date&_count=10`
- C. `GET [base]/Observation?patient=23&_order=desc&_limit=10`
- D. `GET [base]/Observation?patient=23&_sort=date&_count=-10`

**Q132.** A client only needs to know how many Observations patient 23 has, without receiving the resources. Which request does this?

- A. `GET [base]/Observation?patient=23&_total=only`
- B. `GET [base]/Observation?patient=23&_elements=count`
- C. `GET [base]/Observation?patient=23&_summary=count`
- D. `GET [base]/Observation?patient=23&_count=total`

**Q133.** A client wants only the `identifier` and `name` elements of the matching Patient resources. Which request does this?

- A. `GET [base]/Patient?family=Silva&_elements=identifier,name`
- B. `GET [base]/Patient?family=Silva&_include=identifier,name`
- C. `GET [base]/Patient?family=Silva&_summary=identifier,name`
- D. `GET [base]/Patient?family=Silva&_fields=identifier,name`

**Q134.** A client sends `GET [base]/Patient?family:exact=Son`. Which family names match?

- A. "Son", "son" and "Sonnenberg"
- B. "Son" and "son"
- C. "Son" and "Sonnenberg"
- D. Only "Son"

**Q135.** Which request searches Observation and Condition resources together for those updated after 1 January 2026?

- A. `GET [base]/Observation,Condition?_lastUpdated=gt2026-01-01`
- B. `GET [base]?_type=Observation,Condition&_lastUpdated=gt2026-01-01`
- C. `GET [base]/Observation?_include=Condition&_lastUpdated=gt2026-01-01`
- D. `GET [base]/_search?resource=Observation,Condition&_lastUpdated=gt2026-01-01`

**Q136.** A client must not put search criteria in the URL because they contain sensitive data. Which request performs the same Patient search?

- A. `PUT [base]/Patient/_search` with a JSON body
- B. `POST [base]/Patient` with a Parameters resource
- C. `POST [base]/Patient/_search` with the parameters in an `application/x-www-form-urlencoded` body
- D. `GET [base]/Patient/$search` with the parameters in headers

**Q137.** `Observation.subject` can reference several resource types. Which request returns only the Observations whose subject is Patient 23?

- A. `GET [base]/Observation?subject=Patient/23`
- B. `GET [base]/Observation?subject=23:Patient`
- C. `GET [base]/Observation?subject.Patient=23`
- D. `GET [base]/Observation?subject=Patient|23`

## 3D. API responses

**Q138.** A client sends `POST [base]/Patient` with a valid resource to a server that supports versioning. What does a successful response contain?

- A. 200 OK and a `Content-Location` header
- B. 201 Created and a `Location` header such as `[base]/Patient/123/_history/1`
- C. 202 Accepted and no headers
- D. 204 No Content and an `ETag` header only

**Q139.** After an update, a client does not want the server to send the resource back in the response body. Which header should it send?

- A. `Prefer: return=representation`
- B. `Prefer: return=OperationOutcome`
- C. `Accept: none`
- D. `Prefer: return=minimal`

**Q140.** A read response includes the header `ETag: W/"3"`. What is it, and how is it used?

- A. It carries the version id of the resource; the client can send it in `If-Match` for a version-aware update
- B. It is the logical id of the resource; the client sends it in the URL
- C. It is the number of matches; the client uses it for paging
- D. It is an authorization token; the client sends it in `Authorization`

**Q141.** A client holds version 3 of Patient/123 and sends `GET [base]/Patient/123` with `If-None-Match: W/"3"`. The resource has not changed, and the server supports conditional read. What does the server return?

- A. 200 OK with the full resource
- B. 412 Precondition Failed
- C. 304 Not Modified
- D. 404 Not Found

**Q142.** A client sends `PUT [base]/Patient/abc`. No resource with that id exists, and the server allows client-defined ids. What does the server return?

- A. 200 OK
- B. 201 Created
- C. 404 Not Found
- D. 405 Method Not Allowed

**Q143.** `DELETE [base]/Patient/123` returns 204 No Content. What does this mean?

- A. The resource did not exist
- B. The delete was queued and may not happen
- C. The server does not support delete
- D. The delete succeeded and the response has no body

**Q144.** In a searchset Bundle, an entry has `"search": { "mode": "include" }`. What does this mean?

- A. The resource is not itself a match; it was added because of `_include` or `_revinclude`
- B. The resource matched the search criteria
- C. The entry is an OperationOutcome about the search
- D. The resource is contained in another resource

**Q145.** A searchset Bundle has `"total": 250` and 20 entries. What does `total` mean?

- A. The number of entries in this page
- B. The maximum page size of the server
- C. The total number of matching resources across all pages
- D. The number of resources of that type on the server

**Q146.** A search returns the first page of results. How should the client get the next page?

- A. Add `_page=2` to the original URL
- B. Follow the URL given in the Bundle link with relation `next`, exactly as the server supplied it
- C. Add `_offset=20` to the `self` link
- D. Repeat the search with a larger `_count`

**Q147.** A search returns 200 OK. One entry of the searchset Bundle is an OperationOutcome with `search.mode = outcome` and an issue of severity `warning`. What does this mean?

- A. The search failed
- B. The OperationOutcome is one of the matching resources
- C. The client must delete that entry on the server
- D. The search succeeded; the entry carries information or warnings about how the search was processed

**Q148.** Which request returns version 2 of Patient/123?

- A. `GET [base]/Patient/123/_history/2`
- B. `GET [base]/Patient/123?_version=2`
- C. `GET [base]/Patient/123/2`
- D. `GET [base]/Patient/_history/123/2`

**Q149.** A client sends a request without credentials and receives 401. What does this mean, and what should the client do?

- A. The resource does not exist; the client should check the id
- B. The resource is invalid; the client should correct the content
- C. Authorization is required for the interaction; the client should authenticate (for example, obtain or refresh a token) and retry
- D. The server is unavailable; the client should retry later

**Q150.** A client starts a long-running export with `Prefer: respond-async`. The server returns 202 Accepted with a `Content-Location` header. What should the client do?

- A. Treat it as a failure and resend the request
- B. Poll the URL in `Content-Location`; it returns 202 while processing continues and 200 OK when the result is complete
- C. Read the result from the response body
- D. Wait for the server to call the client back; no further request is needed
