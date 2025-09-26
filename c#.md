---
| CodeQL Rule ID (C#)               | Description                                                   |             CWE | ASVS v5.0.0 Controls (expanded)                                |
| --------------------------------- | ------------------------------------------------------------- | --------------: | -------------------------------------------------------------- |
| `cs/sql-injection`                | SQL built from untrusted input (ADO.NET, EF raw SQL)          |              89 | `v5.0.0-1.2.1`, `v5.0.0-1.2.2`, `v5.0.0-1.2.3`, `v5.0.0-1.2.4` |
| `cs/command-line-injection`       | OS commands via `ProcessStartInfo`/`Process.Start`            |              78 | `v5.0.0-1.2.5`                                                 |
| `cs/xpath-injection`              | Untrusted data in XPath (`XPathDocument`, `XPathNavigator`)   |             643 | `v5.0.0-1.2.6`                                                 |
| `cs/ldap-injection`               | Untrusted data in LDAP filters                                |              90 | `v5.0.0-1.2.7`                                                 |
| `cs/expression-injection`         | Dangerous `DataTable.Select`, dynamic LINQ/eval patterns      |          917/95 | `v5.0.0-1.2.8`                                                 |
| `cs/xss`                          | Server-side output sinks causing XSS                          |          79/116 | `v5.0.0-1.3.1`, `v5.0.0-1.3.2`, `v5.0.0-1.3.3`                 |
| `cs/xml-external-entity`          | XXE (e.g., insecure `XmlReaderSettings`, `DtdProcessing`)     |             611 | `v5.0.0-1.2.9`                                                 |
| `cs/unsafe-deserialization`       | BinaryFormatter/NetDataContractSerializer/etc.                |             502 | `v5.0.0-1.4.1`, `v5.0.0-1.4.2`                                 |
| `cs/unsafe-reflection`            | Reflection targets influenced by user input                   |             470 | `v5.0.0-1.5.1`                                                 |
| `cs/path-traversal`               | Untrusted file path joins/reads/writes                        |           22/99 | `v5.0.0-1.6.1`, `v5.0.0-1.6.2`, `v5.0.0-1.6.3`                 |
| `cs/zipslip`                      | Zip traversal on extraction                                   |          471/22 | `v5.0.0-1.6.4`                                                 |
| `cs/ssrf`                         | SSRF via `HttpClient`, `WebRequest` with user URLs            |             918 | `v5.0.0-1.7.1`, `v5.0.0-1.7.2`                                 |
| `cs/open-redirect`                | `Response.Redirect()` or routing with user input              |             601 | `v5.0.0-1.8.1`                                                 |
| `cs/unvalidated-forward`          | Unvalidated server transfer/forward                           |             441 | `v5.0.0-1.8.2`                                                 |
| `cs/antiforgery-disabled`         | Anti-forgery/CSRF protections disabled or missing             |             352 | `v5.0.0-2.1.1`, `v5.0.0-2.1.2`                                 |
| `cs/insecure-tls-validation`      | `ServerCertificateCustomValidationCallback` overly permissive |             295 | `v5.0.0-7.1.1`, `v5.0.0-7.1.3`                                 |
| `cs/unsafe-hostname-verification` | Skipping hostname checks                                      |         346/295 | `v5.0.0-7.1.2`                                                 |
| `cs/weak-crypto-algorithm`        | MD5/SHA-1/ECB etc.                                            |             327 | `v5.0.0-6.1.1`                                                 |
| `cs/insufficient-key-size`        | Short key sizes                                               |             326 | `v5.0.0-6.1.2`                                                 |
| `cs/predictable-random`           | `System.Random` for security usage                            |         330/331 | `v5.0.0-6.1.3`                                                 |
| `cs/cookie-missing-flags`         | Missing `Secure`/`HttpOnly`                                   |             614 | `v5.0.0-8.1.1`, `v5.0.0-8.1.2`                                 |
| `cs/log-sensitive-data`           | Sensitive data in logs / detailed errors                      | 532/200/201/209 | `v5.0.0-9.1.1`, `v5.0.0-9.1.2`, `v5.0.0-9.1.3`                 |

---
>Note: Some rules are suite-dependent. I recommend at least security-extended suites in addition to the default suites and local custom rules can extend this mapping.
Where a CodeQL rule conceptually covers multiple sibling requirements, it has been expanded to all relevant ones.

> References: https://codeql.github.com/codeql-query-help/csharp/
https://codeql.github.com/codeql-query-help/csharp-cwe/
