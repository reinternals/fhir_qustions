# HL7 FHIR Foundational Implementer — Questões de Prática: O Servidor FHIR (tradução PT-BR)

Original em inglês: [question_bank_server.md](question_bank_server.md).

> Nomes de recursos, elementos, códigos, URLs, trechos JSON e nomes de status HTTP foram mantidos em inglês, porque é assim que aparecem na prova e na especificação.

**Escopo:** como um servidor FHIR R4 se comporta e como um cliente descobre o que ele suporta. Continua o [question_bank_pt.md](question_bank_pt.md) (questões 1–150).

| Bloco | Assunto | Questões |
|-------|---------|---------:|
| 4A | Capacidades do servidor (CapabilityStatement) | 151–160 |
| 4B | Comportamento do servidor em create, read, update, patch, delete e histórico | 161–175 |
| 4C | Transactions e batches no servidor | 176–182 |
| 4D | Operações | 183–189 |
| 4E | Formatos, cabeçalhos, segurança e comportamento da busca | 190–200 |

**Continuação:** as questões 201–250, sobre terminologia e perfis, estão em [question_bank_terminology_pt.md](question_bank_terminology_pt.md).

**Formato:** igual ao da prova real: múltipla escolha, uma única melhor resposta, sem consulta, FHIR R4.

**Respostas:** em [question_bank_server_answers_pt.md](question_bank_server_answers_pt.md) (tradução) e [question_bank_server_answers.md](question_bank_server_answers.md) (original), com uma justificativa e a página da especificação R4 para cada uma.

---

# Parte 4 — O Servidor FHIR

## 4A. Capacidades do servidor (CapabilityStatement)

**Q151.** Uma CapabilityStatement descreve o servidor real que está rodando em uma determinada URL. Qual valor de `CapabilityStatement.kind` é esperado?

- A. requirements
- B. capability
- C. instance
- D. implementation

**Q152.** Onde a CapabilityStatement de um servidor declara que um delete condicional pode excluir vários recursos Patient correspondentes de uma só vez?

- A. `rest.resource.conditionalDelete` = `multiple`
- B. `rest.resource.interaction.code` = `conditional-delete-multiple`
- C. `rest.operation.name` = `delete`
- D. `rest.resource.versioning` = `multiple`

**Q153.** Para Patient, a CapabilityStatement de um servidor tem `rest.resource.versioning` = `versioned-update`. O que isso significa?

- A. O servidor não mantém ids de versão
- B. O servidor mantém ids de versão, mas ignora o cabeçalho `If-Match`
- C. O cliente deve colocar o número da versão na URL do update
- D. O servidor suporta `meta.versionId` e suporta updates que levam a versão em conta, com `If-Match`

**Q154.** Para Patient, a CapabilityStatement de um servidor tem `rest.resource.updateCreate` = `false`. Um cliente envia `PUT [base]/Patient/new-001`, e não existe nenhum recurso com esse id. O que o cliente deve esperar?

- A. O servidor cria o recurso com o id `new-001`
- B. O servidor rejeita a requisição, porque não permite que clientes criem recursos com id definido pelo cliente por meio de update
- C. O servidor cria o recurso com outro id e retorna 200 OK
- D. O servidor transforma a requisição em um create condicional

**Q155.** Um cliente precisa verificar se um servidor implementa FHIR R4. Qual fragmento da CapabilityStatement mostra isso?

- A. `"software": { "name": "MyServer", "version": "4.0.1" }`
- B. `"fhirVersion": "4.0.1"`
- C. `"version": "4.0.1"`
- D. `"format": [ "4.0.1" ]`

**Q156.** Onde uma CapabilityStatement mostra que o servidor aceita PATCH para um tipo de recurso, e em quais formatos?

- A. Em `rest.operation`, com uma operação chamada `$patch`
- B. Apenas em `format`
- C. Em `rest.resource.searchParam`
- D. Em `rest.resource.interaction` com o código `patch`, e em `patchFormat`

**Q157.** A CapabilityStatement de um servidor tem `rest.resource.referencePolicy` = `enforced`. O que isso significa?

- A. O servidor só suporta referências a recursos do mesmo servidor
- B. O servidor garante que as referências tenham integridade, por exemplo, que sempre possam ser resolvidas
- C. O servidor só aceita referências lógicas (Reference.identifier)
- D. O servidor ignora as referências dos recursos que armazena

**Q158.** Um cliente quer saber se um servidor suporta `_include=Observation:patient` ao buscar Observations. Onde ele deve procurar?

- A. Em `CapabilityStatement.rest.resource.searchInclude` de Observation
- B. Em `CapabilityStatement.rest.resource.searchParam` de Patient
- C. Em `CapabilityStatement.rest.resource.referencePolicy`
- D. Em `CapabilityStatement.rest.compartment`

**Q159.** Um cliente quer a lista de perfis que um servidor suporta para as Observations que ele manipula. Qual elemento da CapabilityStatement fornece isso?

- A. `implementationGuide`
- B. `rest.resource.searchParam`
- C. `rest.resource.supportedProfile`
- D. O `meta.profile` de qualquer Observation no servidor

**Q160.** A CapabilityStatement de um servidor contém `"rest": [ { "mode": "server", "security": { "cors": true, "service": [ { "coding": [ { "code": "SMART-on-FHIR" } ] } ] } } ]`. O que isso diz a um cliente?

- A. A CapabilityStatement descreve uma aplicação cliente
- B. O servidor não usa nenhuma segurança
- C. Aplicações de navegador em outra origem são bloqueadas
- D. O cliente deve obter autorização seguindo o SMART on FHIR (OAuth 2.0), e o servidor adiciona cabeçalhos CORS

## 4B. Comportamento do servidor em create, read, update, patch, delete e histórico

**Q161.** Um cliente envia `POST [base]/Patient` com um corpo que contém `"id": "abc"`. O que o servidor faz?

- A. Ignora o id do corpo, atribui seu próprio id lógico e o retorna no cabeçalho `Location`
- B. Cria o recurso com o id `abc`
- C. Rejeita a requisição com 400 Bad Request
- D. Rejeita a requisição com 409 Conflict

**Q162.** Um cliente envia um update cujo corpo tem `meta.versionId` = `"1"` e `meta.lastUpdated` = `"2020-01-01T00:00:00Z"`. O recurso está atualmente na versão 5. O que o servidor faz com esses valores de meta?

- A. Armazena-os como foram enviados
- B. Rejeita a requisição com 400 Bad Request
- C. Ignora-os e preenche `meta.versionId` e `meta.lastUpdated` com os valores novos e corretos
- D. Retorna 412 Precondition Failed

**Q163.** Um cliente envia `PUT [base]/Patient?identifier=http://hospital.example.org/mrn|123` (um update condicional) com um Patient sem id. Nenhum paciente existente corresponde. O que acontece?

- A. 404 Not Found
- B. O servidor cria o recurso e retorna 201 Created
- C. 412 Precondition Failed
- D. 200 OK, e nada muda

**Q164.** O mesmo update condicional da Q163 é enviado, mas dois pacientes existentes correspondem ao critério. O que acontece?

- A. Os dois pacientes são atualizados
- B. O primeiro paciente encontrado é atualizado
- C. Um novo paciente é criado
- D. 412 Precondition Failed, porque o critério não foi seletivo o suficiente

**Q165.** Um cliente envia `DELETE [base]/Patient/999`, mas esse recurso já foi excluído. O que o servidor deve retornar?

- A. 200 OK ou 204 No Content; excluir um recurso já excluído não tem efeito
- B. 404 Not Found, sempre
- C. 410 Gone, sempre
- D. 409 Conflict

**Q166.** Um servidor mantém histórico de versões. Patient/123 teve três versões e depois foi excluído. O que `GET [base]/Patient/123/_history` retorna?

- A. Um Bundle vazio
- B. 410 Gone
- C. Um Bundle de histórico em que a entrada mais recente registra a exclusão (método DELETE, sem recurso), seguida das versões anteriores
- D. Apenas a última versão antes da exclusão

**Q167.** Patient/123 foi excluído. O cliente então envia `PUT [base]/Patient/123` com um Patient válido, e o servidor suporta isso. O que acontece?

- A. Nada; um id excluído nunca pode ser usado de novo
- B. O recurso é "trazido de volta à vida" como uma nova versão
- C. O servidor retorna 410 Gone
- D. O cliente precisa antes chamar uma operação `$undelete`

**Q168.** Em que ordem `GET [base]/Patient/123/_history` lista as versões?

- A. A versão mais antiga primeiro
- B. Em ordem alfabética do versionId
- C. Sem ordem definida
- D. A versão mais recente primeiro (as mais antigas por último)

**Q169.** Um cliente quer todas as alterações feitas em recursos Patient desde 1º de janeiro de 2026, incluindo as versões intermediárias. Qual requisição faz isso?

- A. `GET [base]/Patient/_history?_since=2026-01-01T00:00:00Z`
- B. `GET [base]/_history/Patient?since=2026-01-01`
- C. `GET [base]/Patient/_history/2026-01-01`
- D. `GET [base]/Patient?_history=true&_since=2026-01-01`

**Q170.** Qual requisição retorna o histórico de todas as alterações em todos os recursos do servidor?

- A. `GET [base]/*/_history`
- B. `GET [base]/metadata/_history`
- C. `GET [base]/_history`
- D. `GET [base]/Bundle/_history`

**Q171.** Um cliente quer mudar apenas `Patient.active` de Patient/123 para false, sem enviar o recurso inteiro. Qual requisição faz isso?

- A. `PUT [base]/Patient/123` com o corpo `{ "resourceType": "Patient", "active": false }`
- B. `PATCH [base]/Patient/123` com `Content-Type: application/json-patch+json` e o corpo `[ { "op": "replace", "path": "/active", "value": false } ]`
- C. `POST [base]/Patient/123/$patch` com o recurso completo
- D. `PATCH [base]/Patient/123` com `Content-Type: application/fhir+json` e o recurso completo

**Q172.** Patient/123 tem nome, data de nascimento e endereço. Um cliente envia `PUT [base]/Patient/123` com um corpo que contém apenas `"resourceType": "Patient"`, `"id": "123"` e `"active": false`. Qual é o resultado?

- A. O servidor mescla o corpo com o recurso armazenado, então só `active` muda
- B. O servidor rejeita a requisição porque falta o nome
- C. Só `active` é atualizado, porque o servidor ignora elementos ausentes
- D. A nova versão contém apenas o que foi enviado; o nome, a data de nascimento e o endereço não estão mais na versão atual

**Q173.** Quais cabeçalhos um servidor deve retornar na resposta a um read bem-sucedido?

- A. `Location` e `Content-Location`
- B. `Prefer` e `If-Match`
- C. `ETag` (com o versionId) e `Last-Modified` (com o momento da última atualização)
- D. `Authorization` e `WWW-Authenticate`

**Q174.** Um cliente envia `GET [base]/Patient/123` com `If-Modified-Since` contendo uma data posterior à última alteração do recurso. O servidor suporta leitura condicional. O que ele retorna?

- A. 304 Not Modified
- B. 412 Precondition Failed
- C. 200 OK com corpo vazio
- D. 204 No Content

**Q175.** Patient/123 está na versão 3. Um cliente envia um update válido, e ele tem sucesso. O que a resposta contém?

- A. 201 Created e `ETag: W/"3"`
- B. 200 OK e `ETag: W/"4"`
- C. 204 No Content e um cabeçalho `Location` que aponta para a versão 3
- D. 202 Accepted

## 4C. Transactions e batches no servidor

**Q176.** Para qual URL um cliente envia um Bundle do tipo `transaction`?

- A. `POST [base]/Bundle`
- B. `POST [base]/$transaction`
- C. `PUT [base]/Bundle/transaction`
- D. `POST [base]`

**Q177.** Uma transaction contém entradas com os métodos GET, PUT, POST e DELETE. Em que ordem o servidor deve processá-las?

- A. DELETE, depois POST, depois PUT/PATCH, depois GET/HEAD
- B. Na ordem em que aparecem no Bundle
- C. GET primeiro, para que as leituras vejam os dados antes de mudarem
- D. POST, depois DELETE, depois PUT, depois GET

**Q178.** Em uma transaction, a entrada do Patient tem `"fullUrl": "urn:uuid:61ebe359-bfdc-4613-8bf2-c5e300945f0a"` e o Encounter tem `"subject": { "reference": "urn:uuid:61ebe359-bfdc-4613-8bf2-c5e300945f0a" }`. O servidor atribui o id `p77` ao novo Patient. O que o Encounter armazenado contém?

- A. `"reference": "urn:uuid:61ebe359-bfdc-4613-8bf2-c5e300945f0a"`
- B. Nenhum subject, porque referências temporárias são removidas
- C. `"reference": "Patient/p77"`
- D. Uma cópia contida (contained) do Patient

**Q179.** Em uma transaction, um Encounter tem `"subject": { "reference": "Patient?identifier=http://hospital.example.org/mrn|123" }`. O que o servidor faz com essa referência?

- A. Armazena a URL de busca como está
- B. Executa a busca; se exatamente um Patient corresponder, substitui a referência pelo id desse Patient; se nenhum ou vários corresponderem, a transaction falha
- C. Sempre cria um novo Patient com esse identificador
- D. Rejeita a transaction, porque referências não podem conter URLs de busca

**Q180.** Uma transaction que cria três recursos tem sucesso. O que o cliente recebe?

- A. 201 Created com um único cabeçalho `Location`
- B. 202 Accepted e nenhum corpo
- C. Um Bundle do tipo `batch-response` em que algumas entradas podem ter falhado
- D. 200 OK e um Bundle do tipo `transaction-response` com uma entrada para cada entrada da requisição, cada uma com `response.status` e `response.location`

**Q181.** Uma transaction contém duas entradas PUT para o mesmo recurso, `Patient/123`, com conteúdos diferentes. Como o servidor deve tratá-la?

- A. Aplicar as duas, em ordem, de modo que a última prevaleça
- B. Aplicar apenas a primeira
- C. Rejeitar a transaction, porque um recurso só pode aparecer uma vez em uma transaction (por identidade)
- D. Converter o Bundle em um batch

**Q182.** Um cliente envia um Bundle do tipo `batch` em que uma Observation referencia o fullUrl `urn:uuid` de um Patient criado por outra entrada do mesmo batch. Qual afirmação está correta?

- A. Isso não é apropriado: as entradas de um batch não podem depender umas das outras; deve-se usar uma transaction
- B. Funciona, porque o servidor sempre resolve referências urn:uuid em um batch
- C. Funciona apenas se a entrada do Patient vier primeiro
- D. O servidor converte o urn:uuid em uma referência lógica

## 4D. Operações

**Q183.** Qual afirmação sobre como as operações são chamadas em um servidor FHIR está correta?

- A. Operações só podem ser chamadas com GET
- B. Operações são chamadas com POST e um recurso Parameters no corpo; GET só pode ser usado quando a operação não muda o estado e todos os seus parâmetros são primitivos
- C. Operações são chamadas com PUT, porque alteram o servidor
- D. Operações são chamadas com POST [base]/OperationDefinition

**Q184.** Qual destas é uma chamada de operação em nível de instância?

- A. `POST [base]/$process-message`
- B. `GET [base]/ValueSet/$expand?url=http://example.org/vs`
- C. `GET [base]/metadata`
- D. `GET [base]/Patient/123/$everything`

**Q185.** Um servidor oferece uma operação personalizada `$risk-score`. Onde um cliente pode descobrir quais parâmetros ela recebe e o que ela retorna?

- A. Nos parâmetros de busca de `[base]/metadata`
- B. Na StructureDefinition de Patient
- C. Na OperationDefinition referenciada pela CapabilityStatement (`rest.operation.definition` ou `rest.resource.operation.definition`)
- D. No OperationOutcome retornado por qualquer requisição

**Q186.** Uma aplicação precisa preencher uma lista suspensa (drop-down) com todos os códigos de um value set. Qual requisição faz isso?

- A. `GET [base]/ValueSet/$expand?url=http://example.org/fhir/ValueSet/my-codes`
- B. `GET [base]/CodeSystem/$lookup?url=http://example.org/fhir/ValueSet/my-codes`
- C. `GET [base]/ConceptMap/$translate?url=http://example.org/fhir/ValueSet/my-codes`
- D. `GET [base]/ValueSet/$validate-code?url=http://example.org/fhir/ValueSet/my-codes`

**Q187.** Uma aplicação precisa verificar se um determinado código SNOMED CT pertence a um value set. Qual operação é adequada?

- A. `ValueSet/$expand`
- B. `ValueSet/$validate-code`
- C. `CodeSystem/$subsumes`
- D. `ConceptMap/$translate`

**Q188.** Uma aplicação tem o código `8867-4` e precisa do seu nome de exibição (display) no LOINC. Qual requisição faz isso?

- A. `GET [base]/ValueSet/$expand?system=http://loinc.org&code=8867-4`
- B. `GET [base]/ConceptMap/$translate?system=http://loinc.org&code=8867-4`
- C. `GET [base]/CodeSystem/$lookup?system=http://loinc.org&code=8867-4`
- D. `GET [base]/Observation?code=http://loinc.org|8867-4`

**Q189.** Um cliente precisa adicionar um rótulo de segurança ao Patient/123 existente sem enviar o recurso inteiro de novo. Qual requisição faz isso?

- A. `PUT [base]/Patient/123` com apenas `meta.security` no corpo
- B. `POST [base]/Patient/123/_history` com o novo rótulo
- C. `PATCH [base]/Patient/123/meta`
- D. `POST [base]/Patient/123/$meta-add` com um recurso Parameters que leva o meta com o rótulo

## 4E. Formatos, cabeçalhos, segurança e comportamento da busca

**Q190.** Uma ferramenta de navegador não consegue definir o cabeçalho `Accept`, mas precisa da resposta em JSON. O que ela pode fazer?

- A. Adicionar o parâmetro `_format`, por exemplo `?_format=json`; ele sobrepõe o cabeçalho Accept
- B. Adicionar `?accept=json` à URL
- C. Enviar a requisição com POST em vez de GET
- D. Nada; servidores FHIR só retornam XML quando falta o Accept

**Q191.** Qual é o MIME type oficial do FHIR JSON no R4?

- A. `application/json+fhir`
- B. `text/fhir`
- C. `application/fhir+json`
- D. `application/hl7-json`

**Q192.** Um cliente lê Patient/123 com `_summary=true`, muda o número de telefone e envia o resultado de volta com PUT. Qual é o problema?

- A. Não há problema; recursos de resumo são completos
- B. O resumo é um subconjunto do recurso (marcado com a tag SUBSETTED); atualizar com ele removeria os elementos que ficaram de fora, então ele não deve ser a base de um update
- C. Recursos com `_summary=true` não podem ser lidos por um cliente
- D. PUT nunca é permitido depois de uma busca

**Q193.** Um servidor rejeita um create com 422 Unprocessable Entity. Onde o cliente deve procurar para descobrir qual elemento causou o problema?

- A. No cabeçalho `Location`
- B. Em `Bundle.total`
- C. No cabeçalho `WWW-Authenticate`
- D. No OperationOutcome no corpo da resposta (por exemplo, `issue.expression` e `issue.diagnostics`)

**Q194.** Uma aplicação SMART on FHIR obteve um token de acesso. Como ela envia o token ao servidor FHIR?

- A. No cabeçalho `Authorization: Bearer [token]`
- B. Em um elemento `token` dentro de cada recurso
- C. No cabeçalho `If-Match`
- D. Em `meta.security`

**Q195.** Uma aplicação SMART on FHIR precisa de acesso somente leitura às Observations do paciente em contexto. Qual escopo ela deve pedir (sintaxe do SMART App Launch 1.0)?

- A. `user/*.*`
- B. `patient/Observation.write`
- C. `patient/Observation.read`
- D. `system/Patient.read`

**Q196.** Segundo as orientações de segurança do R4, como deve ser protegida a troca de dados de produção com um servidor FHIR?

- A. Com HTTP simples, porque os recursos FHIR têm sua própria criptografia
- B. Com TLS (HTTPS)
- C. Colocando os dados em `meta.security`
- D. Usando XML em vez de JSON

**Q197.** Uma aplicação web servida a partir de `https://app.example.com` chama um servidor FHIR em `https://fhir.example.org`. O navegador bloqueia as respostas. O que o servidor precisa suportar?

- A. CORS (Cross-Origin Resource Sharing), declarado em `rest.security.cors`
- B. O parâmetro `_format`
- C. Leitura condicional
- D. A operação `$everything`

**Q198.** Onde um recurso leva os rótulos de segurança (por exemplo, um código de confidencialidade "restrito") que o servidor usa para controle de acesso?

- A. `meta.tag`
- B. `text.status`
- C. `implicitRules`
- D. `meta.security`

**Q199.** Um cliente precisa do número exato de recursos correspondentes em `Bundle.total`. Caso contrário, o servidor pode dar uma estimativa ou omiti-lo. Qual parâmetro pede isso?

- A. `_count=accurate`
- B. `_total=accurate`
- C. `_summary=total`
- D. `_elements=total`

**Q200.** Um cliente busca MedicationRequests e quer, na mesma resposta, o Medication que cada um referencia e a Organization que fabrica cada Medication. Qual requisição faz isso?

- A. `GET [base]/MedicationRequest?_include=MedicationRequest:medication.manufacturer`
- B. `GET [base]/MedicationRequest?_include=*`
- C. `GET [base]/MedicationRequest?_include=MedicationRequest:medication&_include:iterate=Medication:manufacturer`
- D. `GET [base]/MedicationRequest?_revinclude=Medication:manufacturer`
