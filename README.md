# reviewing-pci-compliance-in-aws-eks

A Kiro skill that performs a read-only PCI DSS v4.0 readiness assessment of Amazon EKS cluster infrastructure. Current version: see [`VERSION`](VERSION).

## Overview

This skill performs a structured, read-only assessment of an EKS cluster against 73 checks across 8 architecture areas derived from the AWS blog post [Building PCI DSS-Compliant Architectures on Amazon EKS](https://aws.amazon.com/blogs/containers/building-pci-dss-compliant-architectures-on-amazon-eks/).

## Features

- **CDE-aware scoping** Differentiates between Cardholder Data Environment (CDE) namespaces and non-CDE namespaces, applying stricter checks to CDE workloads
- **8 architecture pillars** Namespace Isolation, Pod Security, Scheduling, Network Segmentation, Storage Isolation, IAM, Logging/Monitoring, Vulnerability Management
- **PCI DSS v4.0 mapping** Every check maps to specific PCI DSS requirements
- **Scope-configurable** Run all 8 pillars or select specific areas
- **Full findings report** Scorecard + detailed finding blocks with PCI-specific remediation
- **Read-only** Enforced by IAM and RBAC policies in this repo. No cluster mutations; kubectl get/describe and AWS CLI describe/list/get only. The skill does not retrieve pod logs, Secret objects, or Secret values.

## Usage

Tell Kiro:
- "Run a PCI DSS compliance review on my EKS cluster"
- "Validate my EKS cluster for PCI compliance"
- "Check if my CDE namespaces meet PCI DSS requirements"

## Check Summary

| Pillar | Checks | PCI DSS Requirements |
|--------|--------|---------------------|
| Namespace Isolation | NS1-NS9 (9) | Req 1.4, 2.2.1, 7.2.5 |
| Pod Security Controls | PS1-PS14 (14) | Req 2.2, 10.4, 11.5 |
| Scheduling & Node Isolation | SI1-SI5 (5) | Req 2.2.3, 2.2.6 |
| Network Segmentation | NET1-NET11 (11) | Req 1.3, 1.4, 2.2 |
| Storage Isolation | ST1-ST7 (7) | Req 3.5.1.2 |
| IAM Isolation | IAM1-IAM9 (9) | Req 7, 8 |
| Logging & Monitoring | LOG1-LOG10 (10) | Req 10, 11.5.1 |
| Vulnerability Management | VUL1-VUL8 (8) | Req 2.2, 6.2, 6.3 |
| **Total** | **73 checks** | |

## Prerequisites

- kubectl access to the target EKS cluster (read-only)
- AWS CLI configured with read-only IAM permissions
- CloudWatch access for logging/monitoring validation

Run reviews with the least-privilege identities in this repo, not admin credentials:
- IAM: [`evaluations/iam/pci-eval-readonly-policy.json`](evaluations/iam/pci-eval-readonly-policy.json) (read actions only)
- Kubernetes RBAC: [`evaluations/rbac/pci-eval-readonly-clusterrole.yaml`](evaluations/rbac/pci-eval-readonly-clusterrole.yaml) (`get`/`list` only, no Secrets, no pod logs). Edit the binding's group name to match your review identity.

The read-only promise is written in `SKILL.md` and enforced by these two files, so editing the skill text cannot widen access.

## Repository layout
| Path | Purpose |
|------|---------|
| `SKILL.md` | Skill definition: workflow, required access, production-safety rules |
| `references/` | Check index, one grading file per pillar, report format, PCI DSS crosswalk |
| `evaluations/` | promptfoo eval suite, read-only IAM policy and RBAC role, fixtures |
| `eval-reports/`, `datasets/` | Eval results and test data |
| `scripts/validate.py` | Static checks run in CI (read-only policies, version, check counts) |
| `VERSION`, `CHANGELOG.md` | Semantic version and release notes |

## Versioning and reports
The skill uses semantic versions (`VERSION`, tagged `vX.Y.Z`). Every report header records the skill version and commit, so an auditor can tell which version produced a scorecard. SKILL.md lists the PCI DSS version, source blog post, and tool versions the skill was last tested against.

## Contributing
Changes go through pull requests. `CODEOWNERS` routes reviews, `python scripts/validate.py` runs in CI, and changes to `SKILL.md`, `references/` or `evaluations/` need eval results attached. See [CONTRIBUTING](CONTRIBUTING.md#governance-for-skill-changes).

## Disclaimer

This skill provides directional guidance and does not constitute a formal PCI DSS assessment. A Qualified Security Assessor (QSA) must conduct the official assessment.

## Security

See [CONTRIBUTING](CONTRIBUTING.md#security-issue-notifications) for more information.

## License

This library is licensed under the MIT-0 License. See the LICENSE file.
