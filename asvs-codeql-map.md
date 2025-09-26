## Java (Spring Boot–aware) CodeQL Rules to ASVS v5.0.0 Controls Mappings

> This mapping is for SAST-verifiable controls, to be used as reference by security team to build or validate automated checks.



| CodeQL Rule ID                                                            | Description (Spring relevance)                               |                   CWE | ASVS v5.0.0 Controls                                           |
| ------------------------------------------------------------------------- | ------------------------------------------------------------ | --------------------: | -------------------------------------------------------------- |
| `java/sql-injection`                                                      | SQL / JPQL built from untrusted input (JPA, JDBC, Hibernate) |                    89 | `v5.0.0-1.2.1`, `v5.0.0-1.2.2`, `v5.0.0-1.2.3`, `v5.0.0-1.2.4` |
| `java/command-line-injection`                                             | OS command built via string concatenation                    |                    78 | `v5.0.0-1.2.5`                                                 |
| `java/xpath-injection`                                                    | Untrusted data used in XPath expressions                     |                   643 | `v5.0.0-1.2.6`                                                 |
| `java/ldap-injection`                                                     | LDAP queries built from user input                           |                    90 | `v5.0.0-1.2.7`                                                 |
| `java/spring-expression-injection`                                        | Expression Language / SpEL injection (Spring)                |        917 / 095 / 915 | `v5.0.0-1.2.8`                                                |
| `java/mvel-injection`                                                     | MVEL expression injection                                    |              917 / 95 | `v5.0.0-1.2.8`                                                 |
| `java/jexl-injection`                                                     | JEXL expression injection                                    |              917 / 95 | `v5.0.0-1.2.8`                                                 |
| `java/xss`                                                                | Server-side XSS / output sink issues                         |              79 / 116 | `v5.0.0-1.3.1`, `v5.0.0-1.3.2`, `v5.0.0-1.3.3`                 |
| `java/xml-external-entity`                                                | XXE in XML parsers                                           |                   611 | `v5.0.0-1.2.9`                                                 |
| `java/unsafe-deserialization`                                             | Deserialization of untrusted data (Jackson, Java native)     |                   502 | `v5.0.0-1.4.1`, `v5.0.0-1.4.2`                                 |
| `java/unsafe-reflection`                                                  | Reflection targets influenced by user input / bypass         |                   470 | `v5.0.0-1.5.1`                                                 |
| `java/path-injection`                                                     | Untrusted file/path manipulation                             |               22 / 99 | `v5.0.0-1.6.1`, `v5.0.0-1.6.2`                                 |
| `java/partial-path-traversal` / `java/partial-path-traversal-from-remote` | Canonicalization issues enabling traversal                   |                    22 | `v5.0.0-1.6.3`                                                 |
| `java/zipslip`                                                            | Path traversal during archive extraction (Zip Slip)          |              471 / 22 | `v5.0.0-1.6.4`                                                 |
| `java/ssrf`                                                               | SSRF via `RestTemplate` / `WebClient` / user-controlled URLs |                   918 | `v5.0.0-1.7.1`, `v5.0.0-1.7.2`                                 |
| `java/unvalidated-url-redirection`                                        | Open redirect (location or parameter based)                  |                   601 | `v5.0.0-1.8.1`                                                 |
| `java/unvalidated-url-forward`                                            | Unvalidated server forward / dispatch                        |                   441 | `v5.0.0-1.8.2`                                                 |
| `java/spring-disabled-csrf-protection`                                    | Spring Security CSRF explicitly disabled in config           |                   352 | `v5.0.0-2.1.1`                                                 |
| `java/csrf-unprotected-request-type`                                      | State-changing action via GET/HEAD etc. (CSRF risk)          |                   352 | `v5.0.0-2.1.2`                                                 |
| `java/insecure-trustmanager`                                              | TrustManager accepting all certs                             |                   295 | `v5.0.0-7.1.1`                                                 |
| `java/unsafe-hostname-verification`                                       | Hostname verification disabled / overridden                  |             346 / 295 | `v5.0.0-7.1.2`                                                 |
| `java/unsafe-cert-trust`                                                  | Certificate trust / endpoint checks are bypassed             |                   295 | `v5.0.0-7.1.3`                                                 |
| `java/insecure-smtp-ssl`                                                  | JavaMail SSL/TLS without certificate validation              |                   295 | `v5.0.0-7.1.4`                                                 |
| `java/potentially-weak-cryptographic-algorithm`                           | Use of weak algorithms (MD5, SHA-1, ECB)                     |                   327 | `v5.0.0-6.1.1`                                                 |
| `java/insufficient-key-size`                                              | Crypto keys below recommended strength                       |                   326 | `v5.0.0-6.1.2`                                                 |
| `java/predictable-seed` / `randomness rules`                              | Predictable / insufficient randomness                        |             330 / 331 | `v5.0.0-6.1.3`                                                 |
| *(Cookie / session hardening rules if present)*                           | Missing `Secure` / `HttpOnly` / session fixation patterns    |           614 and 565 | `v5.0.0-8.1.1`, `v5.0.0-8.1.2`                                 |
| *(Logging / error exposure rules if present)*                             | Sensitive data in logs / verbose error messages              | 532 / 200 / 201 / 209 | `v5.0.0-9.1.1`, `v5.0.0-9.1.2`, `v5.0.0-9.1.3`                 |
---
>Note: Some rules are suite-dependent. I recommend at least security-extended suites in addition to the default suites and local custom rules can extend this mapping.
Where a CodeQL rule conceptually covers multiple sibling requirements, it has been expanded to all relevant ones.

> References: https://codeql.github.com/codeql-query-help/java/
https://codeql.github.com/codeql-query-help/java-cwe/
