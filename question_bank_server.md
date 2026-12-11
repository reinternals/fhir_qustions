# HL7 FHIR Foundational Implementer — Practice Questions: The FHIR Server

**Scope:** how a FHIR R4 server behaves and how a client finds out what it supports. This continues [question_bank.md](question_bank.md) (questions 1–150).

| Block | Topic | Questions |
|-------|-------|----------:|
| 4A | Server capabilities (CapabilityStatement) | 151–160 |
| 4B | Server behavior for create, read, update, patch, delete and history | 161–175 |
| 4C | Transactions and batches on the server | 176–182 |
| 4D | Operations | 183–189 |
| 4E | Formats, headers, security and search behavior | 190–200 |

**Continued in:** questions 201–250, on terminology and profiles, are in [question_bank_terminology.md](question_bank_terminology.md).

**Format:** same as the real exam: multiple choice, one best answer, closed book, FHIR R4.

**Answers:** in [question_bank_server_answers.md](question_bank_server_answers.md), with a rationale and the R4 spec page for each one.

---

# Part 4 — The FHIR Server

## 4A. Server capabilities (CapabilityStatement)

**Q151.** A CapabilityStatement describes the actual server that is running at a particular URL. Which value of `CapabilityStatement.kind` is expected?

- A. requirements
- B. capability
- C. instance
- D. implementation

**Q152.** Where does a server's CapabilityStatement declare that a conditional delete may delete several matching Patient resources at once?

- A. `rest.resource.conditionalDelete` = `multiple`
- B. `rest.resource.interaction.code` = `conditional-delete-multiple`
- C. `rest.operation.name` = `delete`
- D. `rest.resource.versioning` = `multiple`

**Q153.** For Patient, a server's CapabilityStatement has `rest.resource.versioning` = `versioned-update`. What does this mean?

- A. The server does not keep version ids
- B. The server keeps version ids but ignores the `If-Match` header
- C. The client must put the version number in the update URL
- D. The server supports `meta.versionId` and supports version-aware updates with `If-Match`

**Q154.** For Patient, a server's CapabilityStatement has `rest.resource.updateCreate` = `false`. A client sends `PUT [base]/Patient/new-001`, and no resource with that id exists. What should the client expect?

- A. The server creates the resource with the id `new-001`
- B. The server rejects the request, because it does not allow clients to create resources with a client-defined id through update
- C. The server creates the resource with another id and returns 200 OK
- D. The server turns the request into a conditional create

**Q155.** A client must check that a server implements FHIR R4. Which fragment of the CapabilityStatement shows this?

- A. `"software": { "name": "MyServer", "version": "4.0.1" }`
- B. `"fhirVersion": "4.0.1"`
- C. `"version": "4.0.1"`
- D. `"format": [ "4.0.1" ]`

**Q156.** Where does a CapabilityStatement show that the server accepts PATCH for a resource type, and in which formats?

- A. In `rest.operation`, with an operation named `$patch`
- B. In `format` only
- C. In `rest.resource.searchParam`
- D. In `rest.resource.interaction` with the code `patch`, and in `patchFormat`

**Q157.** A server's CapabilityStatement has `rest.resource.referencePolicy` = `enforced`. What does this mean?

- A. The server only supports references to resources on the same server
- B. The server makes sure that references have integrity, for example that they can always be resolved
- C. The server only accepts logical references (Reference.identifier)
- D. The server ignores the references in the resources it stores

**Q158.** A client wants to know whether a server supports `_include=Observation:patient` when it searches Observations. Where should it look?

- A. `CapabilityStatement.rest.resource.searchInclude` for Observation
- B. `CapabilityStatement.rest.resource.searchParam` for Patient
- C. `CapabilityStatement.rest.resource.referencePolicy`
- D. `CapabilityStatement.rest.compartment`

**Q159.** A client wants the list of profiles that a server supports for the Observation resources it handles. Which element of the CapabilityStatement gives this?

- A. `implementationGuide`
- B. `rest.resource.searchParam`
- C. `rest.resource.supportedProfile`
- D. The `meta.profile` of any Observation on the server

**Q160.** A server's CapabilityStatement contains `"rest": [ { "mode": "server", "security": { "cors": true, "service": [ { "coding": [ { "code": "SMART-on-FHIR" } ] } ] } } ]`. What does this tell a client?

- A. The CapabilityStatement describes a client application
- B. The server does not use any security
- C. Browser-based applications on another origin are blocked
- D. The client should obtain authorization following SMART on FHIR (OAuth 2.0), and the server adds CORS headers

## 4B. Server behavior for create, read, update, patch, delete and history

**Q161.** A client sends `POST [base]/Patient` with a body that contains `"id": "abc"`. What does the server do?

- A. It ignores the id in the body, assigns its own logical id, and returns it in the `Location` header
- B. It creates the resource with the id `abc`
- C. It rejects the request with 400 Bad Request
- D. It rejects the request with 409 Conflict

**Q162.** A client sends an update whose body has `meta.versionId` = `"1"` and `meta.lastUpdated` = `"2020-01-01T00:00:00Z"`. The resource is currently at version 5. What does the server do with these meta values?

- A. It stores them as sent
- B. It rejects the request with 400 Bad Request
- C. It ignores them and populates `meta.versionId` and `meta.lastUpdated` with the new, correct values
- D. It returns 412 Precondition Failed

**Q163.** A client sends `PUT [base]/Patient?identifier=http://hospital.example.org/mrn|123` (a conditional update) with a Patient that has no id. No existing patient matches. What happens?

- A. 404 Not Found
- B. The server creates the resource and returns 201 Created
- C. 412 Precondition Failed
- D. 200 OK, and nothing changes

**Q164.** The same conditional update as in Q163 is sent, but two existing patients match the criteria. What happens?

- A. Both patients are updated
- B. The first patient found is updated
- C. A new patient is created
- D. 412 Precondition Failed, because the criteria were not selective enough

**Q165.** A client sends `DELETE [base]/Patient/999`, but that resource has already been deleted. What should the server return?

- A. 200 OK or 204 No Content; deleting an already deleted resource has no effect
- B. 404 Not Found, always
- C. 410 Gone, always
- D. 409 Conflict

**Q166.** A server keeps version history. Patient/123 had three versions and was then deleted. What does `GET [base]/Patient/123/_history` return?

- A. An empty Bundle
- B. 410 Gone
- C. A history Bundle in which the most recent entry records the deletion (request method DELETE, no resource), followed by the earlier versions
- D. Only the last version before the deletion

**Q167.** Patient/123 was deleted. The client then sends `PUT [base]/Patient/123` with a valid Patient, and the server supports this. What happens?

- A. Nothing; a deleted id can never be used again
- B. The resource is "brought back to life" as a new version
- C. The server returns 410 Gone
- D. The client must first call a `$undelete` operation

**Q168.** In what order does `GET [base]/Patient/123/_history` list the versions?

- A. Oldest version first
- B. In alphabetical order of versionId
- C. In no defined order
- D. Newest version first (oldest versions last)

**Q169.** A client wants all the changes to Patient resources made since 1 January 2026, including the intermediate versions. Which request does this?

- A. `GET [base]/Patient/_history?_since=2026-01-01T00:00:00Z`
- B. `GET [base]/_history/Patient?since=2026-01-01`
- C. `GET [base]/Patient/_history/2026-01-01`
- D. `GET [base]/Patient?_history=true&_since=2026-01-01`

**Q170.** Which request returns the history of all changes to all resources on the server?

- A. `GET [base]/*/_history`
- B. `GET [base]/metadata/_history`
- C. `GET [base]/_history`
- D. `GET [base]/Bundle/_history`

**Q171.** A client wants to change only `Patient.active` of Patient/123 to false, without sending the whole resource. Which request does this?

- A. `PUT [base]/Patient/123` with the body `{ "resourceType": "Patient", "active": false }`
- B. `PATCH [base]/Patient/123` with `Content-Type: application/json-patch+json` and the body `[ { "op": "replace", "path": "/active", "value": false } ]`
- C. `POST [base]/Patient/123/$patch` with the full resource
- D. `PATCH [base]/Patient/123` with `Content-Type: application/fhir+json` and the full resource

**Q172.** Patient/123 has a name, a birth date and an address. A client sends `PUT [base]/Patient/123` with a body that contains only `"resourceType": "Patient"`, `"id": "123"` and `"active": false`. What is the result?

- A. The server merges the body with the stored resource, so only `active` changes
- B. The server rejects the request because name is missing
- C. Only `active` is updated, because the server ignores missing elements
- D. The new version contains only what was sent; the name, birth date and address are no longer in the current version

**Q173.** Which headers should a server return in the response to a successful read?

- A. `Location` and `Content-Location`
- B. `Prefer` and `If-Match`
- C. `ETag` (with the versionId) and `Last-Modified` (with the time of the last update)
- D. `Authorization` and `WWW-Authenticate`

**Q174.** A client sends `GET [base]/Patient/123` with `If-Modified-Since` set to a date after the last change to the resource. The server supports conditional read. What does it return?

- A. 304 Not Modified
- B. 412 Precondition Failed
- C. 200 OK with an empty body
- D. 204 No Content

**Q175.** Patient/123 is at version 3. A client sends a valid update, and it succeeds. What does the response contain?

- A. 201 Created and `ETag: W/"3"`
- B. 200 OK and `ETag: W/"4"`
- C. 204 No Content and a `Location` header that points to version 3
- D. 202 Accepted

## 4C. Transactions and batches on the server

**Q176.** To which URL does a client send a Bundle of type `transaction`?

- A. `POST [base]/Bundle`
- B. `POST [base]/$transaction`
- C. `PUT [base]/Bundle/transaction`
- D. `POST [base]`

**Q177.** A transaction contains entries with the methods GET, PUT, POST and DELETE. In which order must the server process them?

- A. DELETE, then POST, then PUT/PATCH, then GET/HEAD
- B. In the order in which they appear in the Bundle
- C. GET first, so that reads see the data before it changes
- D. POST, then DELETE, then PUT, then GET

**Q178.** In a transaction, the Patient entry has `"fullUrl": "urn:uuid:61ebe359-bfdc-4613-8bf2-c5e300945f0a"` and the Encounter has `"subject": { "reference": "urn:uuid:61ebe359-bfdc-4613-8bf2-c5e300945f0a" }`. The server assigns the id `p77` to the new Patient. What does the stored Encounter contain?

- A. `"reference": "urn:uuid:61ebe359-bfdc-4613-8bf2-c5e300945f0a"`
- B. No subject, because temporary references are removed
- C. `"reference": "Patient/p77"`
- D. A contained copy of the Patient

**Q179.** In a transaction, an Encounter has `"subject": { "reference": "Patient?identifier=http://hospital.example.org/mrn|123" }`. What does the server do with this reference?

- A. It stores the search URL as it is
- B. It runs the search; if exactly one Patient matches, it replaces the reference with that Patient's id; if none or several match, the transaction fails
- C. It always creates a new Patient with that identifier
- D. It rejects the transaction, because references must not contain search URLs

**Q180.** A transaction that creates three resources succeeds. What does the client receive?

- A. 201 Created with a single `Location` header
- B. 202 Accepted and no body
- C. A Bundle of type `batch-response` in which some entries may have failed
- D. 200 OK and a Bundle of type `transaction-response` with one entry per request entry, each with `response.status` and `response.location`

**Q181.** A transaction contains two PUT entries for the same resource, `Patient/123`, with different content. How should the server handle it?

- A. Apply both, in order, so that the last one wins
- B. Apply only the first one
- C. Reject the transaction, because a resource can appear in a transaction only once (by identity)
- D. Convert the Bundle into a batch

**Q182.** A client sends a Bundle of type `batch` in which an Observation refers to the `urn:uuid` fullUrl of a Patient that is created by another entry of the same batch. Which statement is correct?

- A. This is not appropriate: the entries in a batch must not depend on each other; a transaction should be used
- B. It works, because the server always resolves urn:uuid references in a batch
- C. It works only if the Patient entry comes first
- D. The server converts the urn:uuid into a logical reference

## 4D. Operations

**Q183.** Which statement about how operations are invoked on a FHIR server is correct?

- A. Operations can only be invoked with GET
- B. Operations are invoked with POST and a Parameters resource in the body; GET may be used only when the operation does not change state and all its parameters are primitive
- C. Operations are invoked with PUT, because they change the server
- D. Operations are invoked with POST [base]/OperationDefinition

**Q184.** Which of these is an instance-level operation call?

- A. `POST [base]/$process-message`
- B. `GET [base]/ValueSet/$expand?url=http://example.org/vs`
- C. `GET [base]/metadata`
- D. `GET [base]/Patient/123/$everything`

**Q185.** A server offers a custom operation `$risk-score`. Where can a client find out which parameters it takes and what it returns?

- A. In the server's `[base]/metadata` search parameters
- B. In the StructureDefinition of Patient
- C. In the OperationDefinition that the CapabilityStatement references (`rest.operation.definition` or `rest.resource.operation.definition`)
- D. In the OperationOutcome returned by any request

**Q186.** An application must fill a drop-down list with all the codes of a value set. Which request does this?

- A. `GET [base]/ValueSet/$expand?url=http://example.org/fhir/ValueSet/my-codes`
- B. `GET [base]/CodeSystem/$lookup?url=http://example.org/fhir/ValueSet/my-codes`
- C. `GET [base]/ConceptMap/$translate?url=http://example.org/fhir/ValueSet/my-codes`
- D. `GET [base]/ValueSet/$validate-code?url=http://example.org/fhir/ValueSet/my-codes`

**Q187.** An application must check whether a given SNOMED CT code belongs to a value set. Which operation fits?

- A. `ValueSet/$expand`
- B. `ValueSet/$validate-code`
- C. `CodeSystem/$subsumes`
- D. `ConceptMap/$translate`

**Q188.** An application has the code `8867-4` and needs its display name in LOINC. Which request does this?

- A. `GET [base]/ValueSet/$expand?system=http://loinc.org&code=8867-4`
- B. `GET [base]/ConceptMap/$translate?system=http://loinc.org&code=8867-4`
- C. `GET [base]/CodeSystem/$lookup?system=http://loinc.org&code=8867-4`
- D. `GET [base]/Observation?code=http://loinc.org|8867-4`

**Q189.** A client must add a security label to the existing Patient/123 without sending the whole resource again. Which request does this?

- A. `PUT [base]/Patient/123` with only `meta.security` in the body
- B. `POST [base]/Patient/123/_history` with the new label
- C. `PATCH [base]/Patient/123/meta`
- D. `POST [base]/Patient/123/$meta-add` with a Parameters resource that carries the meta with the label

## 4E. Formats, headers, security and search behavior

**Q190.** A browser-based tool cannot set the `Accept` header, but it needs the response in JSON. What can it do?

- A. Add the `_format` parameter, for example `?_format=json`; it overrides the Accept header
- B. Add `?accept=json` to the URL
- C. Send the request with POST instead of GET
- D. Nothing; FHIR servers only return XML when Accept is absent

**Q191.** Which is the official MIME type for FHIR JSON in R4?

- A. `application/json+fhir`
- B. `text/fhir`
- C. `application/fhir+json`
- D. `application/hl7-json`

**Q192.** A client reads Patient/123 with `_summary=true`, changes the phone number, and sends the result back with PUT. What is the problem?

- A. There is no problem; summary resources are complete
- B. The summary is a subset of the resource (marked with the SUBSETTED tag); updating with it would remove the elements that were left out, so it should not be the basis of an update
- C. `_summary=true` resources cannot be read by a client
- D. PUT is never allowed after a search

**Q193.** A server rejects a create with 422 Unprocessable Entity. Where should the client look to find out which element caused the problem?

- A. In the `Location` header
- B. In `Bundle.total`
- C. In the `WWW-Authenticate` header
- D. In the OperationOutcome in the response body (for example `issue.expression` and `issue.diagnostics`)

**Q194.** A SMART on FHIR application has obtained an access token. How does it send the token to the FHIR server?

- A. In the header `Authorization: Bearer [token]`
- B. In a `token` element inside each resource
- C. In the `If-Match` header
- D. In `meta.security`

**Q195.** A SMART on FHIR application needs read-only access to the Observations of the patient in context. Which scope should it request (SMART App Launch 1.0 syntax)?

- A. `user/*.*`
- B. `patient/Observation.write`
- C. `patient/Observation.read`
- D. `system/Patient.read`

**Q196.** According to the R4 security guidance, how should the exchange of production data with a FHIR server be secured?

- A. With plain HTTP, because FHIR resources carry their own encryption
- B. With TLS (HTTPS)
- C. By putting the data in `meta.security`
- D. By using XML instead of JSON

**Q197.** A web application served from `https://app.example.com` calls a FHIR server at `https://fhir.example.org`. The browser blocks the responses. What does the server need to support?

- A. CORS (Cross-Origin Resource Sharing), declared in `rest.security.cors`
- B. The `_format` parameter
- C. Conditional read
- D. The `$everything` operation

**Q198.** Where does a resource carry the security labels (for example a "restricted" confidentiality code) that the server uses for access control?

- A. `meta.tag`
- B. `text.status`
- C. `implicitRules`
- D. `meta.security`

**Q199.** A client needs the exact number of matching resources in `Bundle.total`. The server may otherwise give an estimate or leave it out. Which parameter asks for this?

- A. `_count=accurate`
- B. `_total=accurate`
- C. `_summary=total`
- D. `_elements=total`

**Q200.** A client searches MedicationRequests and wants in the same response the Medication each one references and the Organization that manufactures each Medication. Which request does this?

- A. `GET [base]/MedicationRequest?_include=MedicationRequest:medication.manufacturer`
- B. `GET [base]/MedicationRequest?_include=*`
- C. `GET [base]/MedicationRequest?_include=MedicationRequest:medication&_include:iterate=Medication:manufacturer`
- D. `GET [base]/MedicationRequest?_revinclude=Medication:manufacturer`
