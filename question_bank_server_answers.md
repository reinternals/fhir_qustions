# Answer Key — Practice Questions: The FHIR Server

Questions: [question_bank_server.md](question_bank_server.md). All references are to FHIR R4 (`https://hl7.org/fhir/R4/`), except Q195 (SMART App Launch).

## Quick key

| Q | A | Q | A | Q | A | Q | A | Q | A |
|--:|:-:|--:|:-:|--:|:-:|--:|:-:|--:|:-:|
| 151 | C | 161 | A | 171 | B | 181 | C | 191 | C |
| 152 | A | 162 | C | 172 | D | 182 | A | 192 | B |
| 153 | D | 163 | B | 173 | C | 183 | B | 193 | D |
| 154 | B | 164 | D | 174 | A | 184 | D | 194 | A |
| 155 | B | 165 | A | 175 | B | 185 | C | 195 | C |
| 156 | D | 166 | C | 176 | D | 186 | A | 196 | B |
| 157 | B | 167 | B | 177 | A | 187 | B | 197 | A |
| 158 | A | 168 | D | 178 | C | 188 | C | 198 | D |
| 159 | C | 169 | A | 179 | B | 189 | D | 199 | B |
| 160 | D | 170 | C | 180 | D | 190 | A | 200 | C |

**Scoring by topic:**

| Block | Questions | Topic |
|-------|-----------|-------|
| 4A | 151–160 | Server capabilities (CapabilityStatement) |
| 4B | 161–175 | Server behavior for create, read, update, patch, delete and history |
| 4C | 176–182 | Transactions and batches on the server |
| 4D | 183–189 | Operations |
| 4E | 190–200 | Formats, headers, security and search behavior |

---

## 4A. Server capabilities

**Q151 — C.** `kind` is `instance | capability | requirements`. `instance` describes an actual installation of software; `capability` describes a software product in general; `requirements` describes what a system should do. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q152 — A.** `rest.resource.conditionalDelete` is `not-supported | single | multiple`; `multiple` means the server can delete several matches. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q153 — D.** `versioning` is `no-version | versioned | versioned-update`. `versioned-update` means versionId is supported and the server supports version-aware updates (the client sends `If-Match`). [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html), [http#concurrency](https://hl7.org/fhir/R4/http.html#concurrency)

**Q154 — B.** "Servers can choose whether or not to support client defined ids, and indicate such to the clients using `CapabilityStatement.rest.resource.updateCreate`." With `false`, an update cannot create a resource with a new id. [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q155 — B.** `CapabilityStatement.fhirVersion` is the FHIR version the server implements (`4.0.1` for R4). `software.version` is the version of the server product, and `version` is the business version of the CapabilityStatement itself. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q156 — D.** PATCH is an interaction (`rest.resource.interaction.code` = `patch`), and `patchFormat` lists the patch formats supported (for example `application/json-patch+json`). [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html), [http#patch](https://hl7.org/fhir/R4/http.html#patch)

**Q157 — B.** `referencePolicy` is `literal | logical | resolves | enforced | local`. `enforced`: "The server enforces that references have integrity - e.g. it ensures that references can always be resolved". `local` is option A. [valueset-reference-handling-policy](https://hl7.org/fhir/R4/valueset-reference-handling-policy.html)

**Q158 — A.** `rest.resource.searchInclude` lists the `_include` values supported for that resource type (`searchRevInclude` does the same for `_revinclude`). [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q159 — C.** `rest.resource.supportedProfile` lists the profiles that represent the use cases the system supports for that resource type. `rest.resource.profile` is the base system-wide profile. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q160 — D.** `rest.security.service` names the security service (`OAuth | SMART-on-FHIR | NTLM | Basic | Kerberos | Certificates`), and `cors = true` means the server adds CORS headers. `mode = server` means it describes a server. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html), [security](https://hl7.org/fhir/R4/security.html)

## 4B. Server behavior for the interactions

**Q161 — A.** Create: "The resource does not need to have an id element ... If an id is provided, the server SHALL ignore it." The server returns the new id in the `Location` header. [http#create](https://hl7.org/fhir/R4/http.html#create)

**Q162 — C.** "If the request body includes a meta, the server SHALL ignore the existing versionId and lastUpdated values. The server SHALL populate the meta.versionId and meta.lastUpdated with the new correct values." [http#create](https://hl7.org/fhir/R4/http.html#create), [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q163 — B.** Conditional update with no matches and no id in the body: "The server creates the resource". [http#cond-update](https://hl7.org/fhir/R4/http.html#cond-update)

**Q164 — D.** Conditional update with multiple matches: "The server returns a 412 Precondition Failed error indicating the client's criteria were not selective enough". [http#cond-update](https://hl7.org/fhir/R4/http.html#cond-update)

**Q165 — A.** "Upon successful deletion, or if the resource does not exist at all, the server should return either 200 OK if the response contains a payload, or a 204 No Content with no response payload". Delete is idempotent: deleting an already deleted resource has no effect. [http#delete](https://hl7.org/fhir/R4/http.html#delete)

**Q166 — C.** The history Bundle lists every version, newest first. The deletion appears as an entry with `request.method` = `DELETE` and no resource. Earlier versions remain available through history and vread. [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q167 — B.** Deleted resources "may be 'brought back to life' by a subsequent update interaction using an HTTP PUT"; this creates a new version. FHIR defines no `$undelete` operation. [http#delete](https://hl7.org/fhir/R4/http.html#delete)

**Q168 — D.** History returns "a Bundle with type set to history containing the specified version history, sorted with oldest versions last". [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q169 — A.** History is `[base]/[type]/_history`, and `_since` means "only include resource versions that were created at or after the given instant in time". A search with `_lastUpdated` would return only the current versions, not the intermediate ones. [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q170 — C.** The three history levels are instance `[base]/[type]/[id]/_history`, type `[base]/[type]/_history` and system `[base]/_history`. [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q171 — B.** PATCH changes part of a resource. R4 accepts JSON Patch (`application/json-patch+json`), XML Patch and FHIRPath Patch (a Parameters resource). A PUT always sends the whole resource. [http#patch](https://hl7.org/fhir/R4/http.html#patch)

**Q172 — D.** Update "creates a new current version for an existing resource"; the body is the complete new content, so what is not sent is not in the new version. To change only some elements, use PATCH. [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q173 — C.** The server returns an `ETag` header with the versionId (if versioning is supported) and a `Last-Modified` header. `Location` is returned by create. [http#read](https://hl7.org/fhir/R4/http.html#read), [http#versioning](https://hl7.org/fhir/R4/http.html#versioning)

**Q174 — A.** Conditional read with `If-Modified-Since` or `If-None-Match`: "Servers can return 304 Not Modified where content is unchanged". [http#cread](https://hl7.org/fhir/R4/http.html#cread)

**Q175 — B.** Update returns "200 OK ... if the resource was updated, or a 201 Created status code if the resource was created", with an `ETag` that contains the new versionId. [http#update](https://hl7.org/fhir/R4/http.html#update)

## 4C. Transactions and batches

**Q176 — D.** "The batch and transaction interactions ... POST [base]". `POST [base]/Bundle` would just store the Bundle as a resource. [http#transaction](https://hl7.org/fhir/R4/http.html#transaction)

**Q177 — A.** Transaction processing order: "Process any DELETE interactions, Process any POST interactions, Process any PUT or PATCH interactions, Process any GET or HEAD interactions, Resolve any conditional references". [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q178 — C.** Entries created in a transaction can be referenced by their `fullUrl` (often a `urn:uuid`); the server assigns the ids and "SHALL replace all matching links in the bundle". [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q179 — B.** Conditional references in a transaction: the server runs the search; one match replaces the reference with that resource's id; no match or several matches make the transaction fail. [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q180 — D.** On success the server returns 200 OK with a Bundle of type `transaction-response` that has one entry for each entry of the request, in the same order, with `response.status`, `response.location` and the ETag. [http#transaction-response](https://hl7.org/fhir/R4/http.html#transaction-response)

**Q181 — C.** "A resource can only appear in a transaction once (by identity)." Two entries for Patient/123 make the transaction invalid. [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q182 — A.** In a batch "there SHALL be no interdependencies between the different entries"; references to resources being created in the same batch are not conformant. A transaction resolves these references. [http#transaction](https://hl7.org/fhir/R4/http.html#transaction)

## 4D. Operations

**Q183 — B.** Operations use POST with a Parameters resource in the body (or a single resource when the operation takes only one). GET is allowed when the operation does not affect state and all parameters are primitive. [operations](https://hl7.org/fhir/R4/operations.html)

**Q184 — D.** There are three levels: system `[base]/$op` (A), type `[base]/[type]/$op` (B) and instance `[base]/[type]/[id]/$op` (D). `metadata` is the capabilities interaction, not an operation. [operations](https://hl7.org/fhir/R4/operations.html)

**Q185 — C.** An operation is defined by an OperationDefinition (its parameters, types and return). The CapabilityStatement points to it in `rest.operation.definition` or `rest.resource.operation.definition`. [operationdefinition](https://hl7.org/fhir/R4/operationdefinition.html), [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q186 — A.** `ValueSet/$expand` returns the list of codes in a value set ("the expansion"). [valueset-operation-expand](https://hl7.org/fhir/R4/valueset-operation-expand.html)

**Q187 — B.** `ValueSet/$validate-code` checks whether a code is in a value set. `$subsumes` tests the relationship between two codes; `$translate` uses a ConceptMap. [valueset-operation-validate-code](https://hl7.org/fhir/R4/valueset-operation-validate-code.html)

**Q188 — C.** `CodeSystem/$lookup` takes `system` + `code` and returns details such as the display name. [codesystem-operation-lookup](https://hl7.org/fhir/R4/codesystem-operation-lookup.html)

**Q189 — D.** `$meta-add` "takes a meta, and adds the profiles, tags, and security labels found in it to the nominated resource" (the opposite is `$meta-delete`). A PUT with only meta would replace the whole resource. [resource-operation-meta-add](https://hl7.org/fhir/R4/resource-operation-meta-add.html)

## 4E. Formats, headers, security and search

**Q190 — A.** "Servers SHOULD support the optional `_format` parameter ... This parameter allows a client to override the accept header value when it is unable to set it correctly". Values include `json`, `xml` and the full MIME types. [http#mime-type](https://hl7.org/fhir/R4/http.html#mime-type)

**Q191 — C.** R4 uses `application/fhir+json` and `application/fhir+xml`. `application/json+fhir` was the DSTU2 MIME type. [http#mime-type](https://hl7.org/fhir/R4/http.html#mime-type)

**Q192 — B.** A summary is an incomplete view of the resource and is marked with the `SUBSETTED` tag in `meta.tag`. Sending it back with PUT would replace the stored resource and lose the elements that were left out. [search#summary](https://hl7.org/fhir/R4/search.html#summary)

**Q193 — D.** When an interaction fails, servers SHOULD return an OperationOutcome that describes the problem; `issue.expression` shows where, and `issue.diagnostics` gives details. [http#Status-Codes](https://hl7.org/fhir/R4/http.html#Status-Codes), [operationoutcome](https://hl7.org/fhir/R4/operationoutcome.html)

**Q194 — A.** OAuth 2.0 bearer tokens are sent in the `Authorization: Bearer` header on each request to the FHIR server. [SMART App Launch](https://hl7.org/fhir/smart-app-launch/), [security](https://hl7.org/fhir/R4/security.html)

**Q195 — C.** In SMART App Launch 1.0, scopes have the form `[patient|user|system]/[ResourceType].[read|write|*]`; `patient/Observation.read` gives read access to the Observations of the patient in context. (SMART 2.0 uses `patient/Observation.rs`.) [SMART scopes](https://hl7.org/fhir/smart-app-launch/STU1/scopes-and-launch-context/index.html)

**Q196 — B.** "All exchange of production data should be secured using TLS/SSL (e.g. HTTPS)." [security](https://hl7.org/fhir/R4/security.html)

**Q197 — A.** Browser applications calling a server on another origin need CORS; the CapabilityStatement declares this in `rest.security.cors`. [security](https://hl7.org/fhir/R4/security.html), [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q198 — D.** `meta.security` carries security labels (such as confidentiality codes) that "connect a specific resource to the overall security policy and infrastructure". `meta.tag` is for workflow tags. [security-labels](https://hl7.org/fhir/R4/security-labels.html), [resource#Meta](https://hl7.org/fhir/R4/resource.html#Meta)

**Q199 — B.** `_total` takes `none | estimate | accurate`; `accurate` asks the server to calculate the exact number of matches. [search#total](https://hl7.org/fhir/R4/search.html#total)

**Q200 — C.** `_include` adds what the matches reference; `_include:iterate` also applies the include to the resources that were added (here, from Medication to its manufacturer). [search#include](https://hl7.org/fhir/R4/search.html#include)
