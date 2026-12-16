# Changelog

Releases use semantic versions. A change to check logic, grading or PCI DSS mappings is
at least a minor version; wording fixes are patch versions. Tag releases as `vX.Y.Z`.

## [0.1.0]
- First versioned release: 73 checks across 8 pillars, mapped to PCI DSS v4.0.
- Adds CODEOWNERS, a Kubernetes RBAC read-only role, static validation in CI, and the
  skill version in every report.
