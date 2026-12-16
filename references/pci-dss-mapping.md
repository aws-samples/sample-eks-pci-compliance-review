# PCI DSS v4.0 Requirement Coverage Crosswalk

This document maps PCI DSS v4.0 requirements to the specific checks in this skill that validate them. Use this for the report's §7 PCI DSS Requirement Coverage section.

## Requirement 1: Install and Maintain Network Security Controls

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 1.3.2 | Restrict inbound/outbound traffic to CDE | NET1, NET2, NET3, NET6, NET8, NET10 |
| 1.4.1 | NSCs between trusted and untrusted networks | NET1, NET5, NET10, NS1, NS7 |
| 1.4.2 | Inbound traffic from untrusted to CDE restricted | NET2 |
| 1.4.4 | Outbound traffic from CDE restricted | NET3, NET9, NET11 |

## Requirement 2: Apply Secure Configurations to All System Components

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 2.2 | System components configured securely | PS1, PS3, PS4, PS5, PS6, PS13, PS14, NET4, ST5, VUL4 |
| 2.2.1 | Single purpose, resource limits | NS4, NS5, PS1 |
| 2.2.3 | Primary functions with different security levels separated | PS7, SI1, SI2, SI5, ST4 |
| 2.2.6 | Security parameters prevent misuse | NS8, PS8, PS9, PS10, PS11, PS13, SI3, SI4, ST3 |

## Requirement 3: Protect Stored Account Data

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 3.5.1 | Render PAN unreadable anywhere it is stored | ST1, ST2, ST6, ST7 |
| 3.5.1.2 | Disk-level or partition-level encryption is used only on removable media, or PAN is also rendered unreadable by another mechanism | ST1, ST2 (**manual attestation required**, see note below) |
| 3.6.1 | Procedures protect cryptographic keys used to protect stored account data | ST7 |

> **3.5.1.2 note:** EBS, EFS or KMS encryption is disk-level encryption. For non-removable media, PAN must also be rendered unreadable by another mechanism (for example application-level tokenization or encryption). This skill cannot observe that mechanism, so a requirement 3.5.1.2 roll-up is at most "Partially supported (needs manual evidence)".

## Requirement 6: Develop and Maintain Secure Systems and Software

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 6.2.3 | Continuous vulnerability scanning | VUL1, VUL2, VUL5 |
| 6.2.4 | Vulnerability scanning tools | VUL2 |
| 6.3.1 | Identify and rank security vulnerabilities | VUL3, VUL6, VUL8 |
| 6.3.3 | Critical patches within one month | VUL7 |

## Requirement 7: Restrict Access to System Components and Cardholder Data

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 7.2.5 | Least privilege access | NS2, NS3, NS6, NS9, IAM1, IAM2, IAM3, IAM4, IAM7, IAM9 |
| 7.3.1 | Access control system covers all system components | IAM6 |
| 7.3.2 | Access control system enforces permissions per assigned roles | IAM6 |
| 7.3.3 | Access control system defaults to deny-all | NS3, IAM7 (inferred: Kubernetes RBAC denies by default, so evidence is the absence of wildcard or cluster-admin grants) |

## Requirement 8: Identify Users and Authenticate Access

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 8.4.1 | MFA for non-console administrative access into the CDE | IAM5 |
| 8.4.2 | MFA for all access into the CDE | IAM5 |
| 8.6.3 | Credentials for system and application accounts protected and changed periodically (interpretation) | IAM8 |

## Requirement 10: Log and Monitor All Access

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 10.2.1 | Audit log captures user access/admin actions | LOG1, LOG2, LOG4, NET7 |
| 10.2.2 | Audit log includes event details | LOG3, LOG6 |
| 10.3.1 | Read-only access to audit logs | LOG9 |
| 10.3.2 | Audit logs protected from modification | LOG9 |
| 10.3.3 | Audit log files promptly backed up to a secure central log server | LOG1, LOG3 (logs are delivered to CloudWatch Logs) |
| 10.3.4 | File integrity monitoring or change detection on audit logs | LOG2 (CloudTrail log file validation) |
| 10.4 | Audit logs reviewed for anomalies | PS2, PS12, LOG8, LOG10 |
| 10.5.1 | Audit log history retained at least 12 months, 3 months immediately available | LOG5 |

## Requirement 11: Test Security of Systems and Networks Regularly

| Sub-Requirement | Description | Covered By |
|----------------|-------------|------------|
| 11.5.1 | Intrusion detection/prevention | PS12, LOG7 |
| 11.5.2 | Change-detection mechanism for critical files | None (manual attestation). PSA enforcement is prevention, not change detection, so it is not mapped to PS1. |

## Requirements NOT Covered by This Skill

The following PCI DSS requirements are **out of scope** for this EKS infrastructure review:

| Requirement | Reason |
|-------------|--------|
| Req 3 (beyond 3.5.1.2) | Application-level PAN tokenization/masking — not infrastructure |
| Req 4 | Protect cardholder data in transit over open networks — application-level TLS |
| Req 5 | Protect systems from malware. Not assessed directly; PS12 and LOG7 give partial signal for 5.2.1 only |
| Req 9 | Restrict physical access — AWS responsibility in shared responsibility model |
| Req 12 | Information security policy — organizational policy, not infrastructure |

## Usage

When producing the report's §7 PCI DSS Requirement Coverage section:
1. List each PCI DSS requirement from this crosswalk
2. For each, show the check IDs that cover it
3. Roll up each requirement from the results of its covering checks. Use the first row that matches:

| Covering checks | Result |
|-----------------|--------|
| None (manual attestation only, e.g. 11.5.2) | Not assessed (manual attestation) |
| Any FAIL | Gap identified |
| All N/A | Not assessed |
| Some PASS, the rest N/A | Partially assessed (some checks N/A) |
| All PASS and the requirement has a manual-attestation note (3.5.1.2) | Partially supported (needs manual evidence) |
| All PASS | Supported |
