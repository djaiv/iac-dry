Threat model

# 🧱 Threat Modeling Pre-Session Stakeholder Questionnaire

**Integration Name:**  
**Date:**  
**Prepared By:**  
**Reviewer(s):**  
**Vendor:**  
**Integration Type:** API / Webhook / ETL / Other  
**Environment:** Dev / QA / Prod  

---

## 🧭 1. Business & Product Owners

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | What specific business function does this integration enable? | | | |
| 2 | Which user groups or customer segments will rely on this integration? | | | |
| 3 | What happens to business operations if this API integration fails or is compromised? | | | |
| 4 | What types of data will be exchanged (PII, financial, health, etc.)? | | | |
| 5 | What data ownership boundaries exist between us and the vendor? | | | |
| 6 | Are there regulatory or contractual obligations tied to this integration (GDPR, HIPAA, PCI DSS)? | | | |
| 7 | Who is the business owner/accountable contact for approving this integration? | | | |

---

## ⚙️ 2. Engineering / API Developers

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | What is the API integration pattern (push, pull, webhook, etc.)? | | | |
| 2 | Where is our API hosted (Azure API Mgmt, AWS API Gateway, etc.)? | | | |
| 3 | What authentication mechanism is used between systems (API key, OAuth2, mTLS)? | | | |
| 4 | Which data fields are shared and are they encrypted or masked? | | | |
| 5 | Does the vendor access production or sanitized data copies? | | | |
| 6 | What validation and rate-limiting mechanisms are implemented? | | | |
| 7 | Where are API credentials/secrets stored (Key Vault, Secrets Manager)? | | | |
| 8 | Is there a sandbox/test environment for integration testing? | | | |
| 9 | Who maintains API documentation and versioning? | | | |

---

## ☁️ 3. Cloud & Infrastructure

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | How does the vendor connect (public internet, private link, VPN)? | | | |
| 2 | What network controls are enforced (firewall, NSG, IP whitelist)? | | | |
| 3 | Is the API hosted in a DMZ or integration zone? | | | |
| 4 | Are monitoring/Defender/GuardDuty rules configured? | | | |
| 5 | How are API access logs centralized (SIEM, Log Analytics)? | | | |
| 6 | What incident response or alerting pipeline exists for API misuse? | | | |
| 7 | Where does TLS termination occur? | | | |

---

## 🔐 4. Identity & Access Management (IAM)

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | Who authenticates users — our IdP or vendor’s? | | | |
| 2 | What attributes/claims are shared (email, role, org ID)? | | | |
| 3 | Does the vendor support SCIM or JIT provisioning? | | | |
| 4 | How are tokens/credentials rotated and managed? | | | |
| 5 | Are API permissions scoped to least privilege? | | | |
| 6 | Are break-glass or emergency access accounts defined? | | | |
| 7 | Can logs be correlated to user identities across both systems? | | | |

---

## 🧮 5. Data Governance / Privacy

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | Does the vendor process or store PII? | | | |
| 2 | In what region is vendor data stored? | | | |
| 3 | What is vendor data retention and deletion policy? | | | |
| 4 | Does the vendor support customer-managed encryption keys? | | | |
| 5 | Has a DPA or privacy assessment been completed? | | | |
| 6 | How are Right-to-Erasure requests handled? | | | |
| 7 | Are sub-processors involved (AWS, Azure, etc.)? | | | |

---

## 🧱 6. Vendor Security & Risk Management

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | What security certifications does the vendor hold (SOC2, ISO 27001, etc.)? | | | |
| 2 | What encryption standards are used in transit and at rest? | | | |
| 3 | When was the last pen test or 3rd-party audit completed? | | | |
| 4 | How are incidents reported (timeline, communication channel)? | | | |
| 5 | Does the vendor provide audit logs or SIEM integration? | | | |
| 6 | What is vendor’s change management process for API updates? | | | |
| 7 | Are vulnerability scans or patch cycles continuous? | | | |

---

## ⚖️ 7. Legal / Procurement

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | Is there an MSA or Security Addendum defining responsibilities? | | | |
| 2 | Are breach notification SLAs defined and agreed upon? | | | |
| 3 | Can sub-contractors access our data? | | | |
| 4 | Who bears remediation liability after an incident? | | | |
| 5 | Has a vendor risk assessment been completed? | | | |
| 6 | Are data deletion and contract termination clauses defined? | | | |

---

## 🧩 8. Session Preparation & Logistics

| # | Question | Response | Responsible Team/Person | Comments |
|---|-----------|-----------|--------------------------|-----------|
| 1 | Who owns the architecture diagram for this integration? | | | |
| 2 | Which teams will present their component (API, IAM, Data, etc.)? | | | |
| 3 | Which environment will be modeled (Dev, QA, Prod)? | | | |
| 4 | Who will facilitate and scribe during the threat modeling session? | | | |
| 5 | Which threat modeling method will be used (STRIDE, PASTA, etc.)? | | | |

---


