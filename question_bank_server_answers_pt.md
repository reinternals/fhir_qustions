# Gabarito — Questões de Prática: O Servidor FHIR (tradução PT-BR)

Questões: [question_bank_server_pt.md](question_bank_server_pt.md) (tradução) e [question_bank_server.md](question_bank_server.md) (original). Original em inglês: [question_bank_server_answers.md](question_bank_server_answers.md). Todas as referências são do FHIR R4 (`https://hl7.org/fhir/R4/`), exceto a Q195 (SMART App Launch).

> Nomes de recursos, elementos, códigos, URLs, cabeçalhos HTTP e nomes de status foram mantidos em inglês. As citações da especificação foram traduzidas; SHALL/SHOULD aparecem entre parênteses quando ajudam a reconhecer o termo na prova.

## Gabarito rápido

| Q | R | Q | R | Q | R | Q | R | Q | R |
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

**Pontuação por assunto:**

| Bloco | Questões | Assunto |
|-------|----------|---------|
| 4A | 151–160 | Capacidades do servidor (CapabilityStatement) |
| 4B | 161–175 | Comportamento do servidor em create, read, update, patch, delete e histórico |
| 4C | 176–182 | Transactions e batches no servidor |
| 4D | 183–189 | Operações |
| 4E | 190–200 | Formatos, cabeçalhos, segurança e comportamento da busca |

---

## 4A. Capacidades do servidor

**Q151 — C.** `kind` é `instance | capability | requirements`. `instance` descreve uma instalação real de software; `capability` descreve um produto de software em geral; `requirements` descreve o que um sistema deveria fazer. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q152 — A.** `rest.resource.conditionalDelete` é `not-supported | single | multiple`; `multiple` significa que o servidor pode excluir várias correspondências. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q153 — D.** `versioning` é `no-version | versioned | versioned-update`. `versioned-update` significa que o versionId é suportado e que o servidor suporta updates que levam a versão em conta (o cliente envia `If-Match`). [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html), [http#concurrency](https://hl7.org/fhir/R4/http.html#concurrency)

**Q154 — B.** "Os servidores podem escolher se suportam ou não ids definidos pelo cliente, e indicar isso aos clientes usando `CapabilityStatement.rest.resource.updateCreate`." Com `false`, um update não pode criar um recurso com um id novo. [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q155 — B.** `CapabilityStatement.fhirVersion` é a versão do FHIR que o servidor implementa (`4.0.1` para o R4). `software.version` é a versão do produto do servidor, e `version` é a versão de negócio da própria CapabilityStatement. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q156 — D.** PATCH é uma interação (`rest.resource.interaction.code` = `patch`), e `patchFormat` lista os formatos de patch suportados (por exemplo, `application/json-patch+json`). [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html), [http#patch](https://hl7.org/fhir/R4/http.html#patch)

**Q157 — B.** `referencePolicy` é `literal | logical | resolves | enforced | local`. `enforced`: "O servidor garante que as referências tenham integridade — por exemplo, garante que as referências sempre possam ser resolvidas". `local` é a opção A. [valueset-reference-handling-policy](https://hl7.org/fhir/R4/valueset-reference-handling-policy.html)

**Q158 — A.** `rest.resource.searchInclude` lista os valores de `_include` suportados para aquele tipo de recurso (`searchRevInclude` faz o mesmo para `_revinclude`). [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q159 — C.** `rest.resource.supportedProfile` lista os perfis que representam os casos de uso que o sistema suporta para aquele tipo de recurso. `rest.resource.profile` é o perfil base de todo o sistema. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q160 — D.** `rest.security.service` indica o serviço de segurança (`OAuth | SMART-on-FHIR | NTLM | Basic | Kerberos | Certificates`), e `cors = true` significa que o servidor adiciona cabeçalhos CORS. `mode = server` significa que descreve um servidor. [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html), [security](https://hl7.org/fhir/R4/security.html)

## 4B. Comportamento do servidor nas interações

**Q161 — A.** Create: "O recurso não precisa ter um elemento id ... Se um id for fornecido, o servidor DEVE (SHALL) ignorá-lo." O servidor retorna o novo id no cabeçalho `Location`. [http#create](https://hl7.org/fhir/R4/http.html#create)

**Q162 — C.** "Se o corpo da requisição incluir um meta, o servidor DEVE (SHALL) ignorar os valores existentes de versionId e lastUpdated. O servidor DEVE (SHALL) preencher meta.versionId e meta.lastUpdated com os novos valores corretos." [http#create](https://hl7.org/fhir/R4/http.html#create), [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q163 — B.** Update condicional sem correspondências e sem id no corpo: "O servidor cria o recurso". [http#cond-update](https://hl7.org/fhir/R4/http.html#cond-update)

**Q164 — D.** Update condicional com várias correspondências: "O servidor retorna um erro 412 Precondition Failed indicando que o critério do cliente não foi seletivo o suficiente". [http#cond-update](https://hl7.org/fhir/R4/http.html#cond-update)

**Q165 — A.** "Após uma exclusão bem-sucedida, ou se o recurso nem sequer existir, o servidor deveria retornar 200 OK se a resposta contiver um corpo, ou 204 No Content sem corpo na resposta". O delete é idempotente: excluir um recurso já excluído não tem efeito. [http#delete](https://hl7.org/fhir/R4/http.html#delete)

**Q166 — C.** O Bundle de histórico lista todas as versões, da mais recente para a mais antiga. A exclusão aparece como uma entrada com `request.method` = `DELETE` e sem recurso. As versões anteriores continuam disponíveis pelo histórico e pelo vread. [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q167 — B.** Recursos excluídos "podem ser 'trazidos de volta à vida' por uma interação de update posterior usando HTTP PUT"; isso cria uma nova versão. O FHIR não define nenhuma operação `$undelete`. [http#delete](https://hl7.org/fhir/R4/http.html#delete)

**Q168 — D.** O histórico retorna "um Bundle com tipo history contendo o histórico de versões especificado, ordenado com as versões mais antigas por último". [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q169 — A.** O histórico é `[base]/[tipo]/_history`, e `_since` significa "incluir apenas as versões de recursos criadas no instante informado ou depois dele". Uma busca com `_lastUpdated` retornaria apenas as versões atuais, não as intermediárias. [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q170 — C.** Os três níveis de histórico são instância `[base]/[tipo]/[id]/_history`, tipo `[base]/[tipo]/_history` e sistema `[base]/_history`. [http#history](https://hl7.org/fhir/R4/http.html#history)

**Q171 — B.** PATCH altera parte de um recurso. O R4 aceita JSON Patch (`application/json-patch+json`), XML Patch e FHIRPath Patch (um recurso Parameters). Um PUT sempre envia o recurso inteiro. [http#patch](https://hl7.org/fhir/R4/http.html#patch)

**Q172 — D.** O update "cria uma nova versão atual de um recurso existente"; o corpo é o conteúdo novo completo, então o que não foi enviado não está na nova versão. Para alterar apenas alguns elementos, use PATCH. [http#update](https://hl7.org/fhir/R4/http.html#update)

**Q173 — C.** O servidor retorna um cabeçalho `ETag` com o versionId (se suportar versionamento) e um cabeçalho `Last-Modified`. `Location` é retornado pelo create. [http#read](https://hl7.org/fhir/R4/http.html#read), [http#versioning](https://hl7.org/fhir/R4/http.html#versioning)

**Q174 — A.** Leitura condicional com `If-Modified-Since` ou `If-None-Match`: "Os servidores podem retornar 304 Not Modified quando o conteúdo não mudou". [http#cread](https://hl7.org/fhir/R4/http.html#cread)

**Q175 — B.** O update retorna "200 OK ... se o recurso foi atualizado, ou um código de status 201 Created se o recurso foi criado", com um `ETag` que contém o novo versionId. [http#update](https://hl7.org/fhir/R4/http.html#update)

## 4C. Transactions e batches

**Q176 — D.** "As interações batch e transaction ... POST [base]". `POST [base]/Bundle` apenas armazenaria o Bundle como um recurso. [http#transaction](https://hl7.org/fhir/R4/http.html#transaction)

**Q177 — A.** Ordem de processamento da transaction: "Processar as interações DELETE, processar as interações POST, processar as interações PUT ou PATCH, processar as interações GET ou HEAD, resolver as referências condicionais". [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q178 — C.** Entradas criadas em uma transaction podem ser referenciadas pelo seu `fullUrl` (muitas vezes um `urn:uuid`); o servidor atribui os ids e "DEVE (SHALL) substituir todos os links correspondentes no bundle". [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q179 — B.** Referências condicionais em uma transaction: o servidor executa a busca; uma correspondência substitui a referência pelo id desse recurso; nenhuma ou várias correspondências fazem a transaction falhar. [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q180 — D.** Em caso de sucesso, o servidor retorna 200 OK com um Bundle do tipo `transaction-response` que tem uma entrada para cada entrada da requisição, na mesma ordem, com `response.status`, `response.location` e o ETag. [http#transaction-response](https://hl7.org/fhir/R4/http.html#transaction-response)

**Q181 — C.** "Um recurso só pode aparecer em uma transaction uma vez (por identidade)." Duas entradas para Patient/123 tornam a transaction inválida. [http#trules](https://hl7.org/fhir/R4/http.html#trules)

**Q182 — A.** Em um batch "NÃO DEVE (SHALL) haver interdependências entre as diferentes entradas"; referências a recursos que estão sendo criados no mesmo batch não estão em conformidade. Uma transaction resolve essas referências. [http#transaction](https://hl7.org/fhir/R4/http.html#transaction)

## 4D. Operações

**Q183 — B.** As operações usam POST com um recurso Parameters no corpo (ou um único recurso, quando a operação recebe só um). GET é permitido quando a operação não afeta o estado e todos os parâmetros são primitivos. [operations](https://hl7.org/fhir/R4/operations.html)

**Q184 — D.** Há três níveis: sistema `[base]/$op` (A), tipo `[base]/[tipo]/$op` (B) e instância `[base]/[tipo]/[id]/$op` (D). `metadata` é a interação capabilities, não uma operação. [operations](https://hl7.org/fhir/R4/operations.html)

**Q185 — C.** Uma operação é definida por uma OperationDefinition (seus parâmetros, tipos e retorno). A CapabilityStatement aponta para ela em `rest.operation.definition` ou `rest.resource.operation.definition`. [operationdefinition](https://hl7.org/fhir/R4/operationdefinition.html), [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q186 — A.** `ValueSet/$expand` retorna a lista de códigos de um value set ("a expansão"). [valueset-operation-expand](https://hl7.org/fhir/R4/valueset-operation-expand.html)

**Q187 — B.** `ValueSet/$validate-code` verifica se um código está em um value set. `$subsumes` testa a relação entre dois códigos; `$translate` usa um ConceptMap. [valueset-operation-validate-code](https://hl7.org/fhir/R4/valueset-operation-validate-code.html)

**Q188 — C.** `CodeSystem/$lookup` recebe `system` + `code` e retorna detalhes como o nome de exibição (display). [codesystem-operation-lookup](https://hl7.org/fhir/R4/codesystem-operation-lookup.html)

**Q189 — D.** `$meta-add` "recebe um meta e adiciona os perfis, tags e rótulos de segurança nele encontrados ao recurso indicado" (o oposto é `$meta-delete`). Um PUT só com meta substituiria o recurso inteiro. [resource-operation-meta-add](https://hl7.org/fhir/R4/resource-operation-meta-add.html)

## 4E. Formatos, cabeçalhos, segurança e busca

**Q190 — A.** "Os servidores DEVERIAM (SHOULD) suportar o parâmetro opcional `_format` ... Esse parâmetro permite que um cliente sobreponha o valor do cabeçalho Accept quando não consegue defini-lo corretamente". Os valores incluem `json`, `xml` e os MIME types completos. [http#mime-type](https://hl7.org/fhir/R4/http.html#mime-type)

**Q191 — C.** O R4 usa `application/fhir+json` e `application/fhir+xml`. `application/json+fhir` era o MIME type do DSTU2. [http#mime-type](https://hl7.org/fhir/R4/http.html#mime-type)

**Q192 — B.** Um resumo é uma visão incompleta do recurso e é marcado com a tag `SUBSETTED` em `meta.tag`. Enviá-lo de volta com PUT substituiria o recurso armazenado e perderia os elementos que ficaram de fora. [search#summary](https://hl7.org/fhir/R4/search.html#summary)

**Q193 — D.** Quando uma interação falha, os servidores DEVERIAM (SHOULD) retornar um OperationOutcome que descreve o problema; `issue.expression` mostra onde, e `issue.diagnostics` dá detalhes. [http#Status-Codes](https://hl7.org/fhir/R4/http.html#Status-Codes), [operationoutcome](https://hl7.org/fhir/R4/operationoutcome.html)

**Q194 — A.** Os tokens bearer do OAuth 2.0 são enviados no cabeçalho `Authorization: Bearer` em cada requisição ao servidor FHIR. [SMART App Launch](https://hl7.org/fhir/smart-app-launch/), [security](https://hl7.org/fhir/R4/security.html)

**Q195 — C.** No SMART App Launch 1.0, os escopos têm a forma `[patient|user|system]/[TipoDeRecurso].[read|write|*]`; `patient/Observation.read` dá acesso de leitura às Observations do paciente em contexto. (O SMART 2.0 usa `patient/Observation.rs`.) [Escopos SMART](https://hl7.org/fhir/smart-app-launch/STU1/scopes-and-launch-context/index.html)

**Q196 — B.** "Toda troca de dados de produção deveria ser protegida usando TLS/SSL (por exemplo, HTTPS)." [security](https://hl7.org/fhir/R4/security.html)

**Q197 — A.** Aplicações de navegador que chamam um servidor em outra origem precisam de CORS; a CapabilityStatement declara isso em `rest.security.cors`. [security](https://hl7.org/fhir/R4/security.html), [capabilitystatement](https://hl7.org/fhir/R4/capabilitystatement.html)

**Q198 — D.** `meta.security` leva rótulos de segurança (como códigos de confidencialidade) que "ligam um recurso específico à política e à infraestrutura geral de segurança". `meta.tag` é para tags de fluxo de trabalho. [security-labels](https://hl7.org/fhir/R4/security-labels.html), [resource#Meta](https://hl7.org/fhir/R4/resource.html#Meta)

**Q199 — B.** `_total` recebe `none | estimate | accurate`; `accurate` pede que o servidor calcule o número exato de correspondências. [search#total](https://hl7.org/fhir/R4/search.html#total)

**Q200 — C.** `_include` adiciona o que os resultados referenciam; `_include:iterate` aplica o include também aos recursos que foram adicionados (aqui, do Medication para o seu fabricante). [search#include](https://hl7.org/fhir/R4/search.html#include)
