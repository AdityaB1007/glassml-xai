# Definition of Done

An implementation task is complete when the reviewer can confirm all applicable items:

- The change meets an approved specification and authorized scope, and every relevant acceptance criterion has verification evidence.
- Applicable tests were executed and results, failures, uncertainty and unsupported cases are reported accurately. Skipped required verification leaves the criterion open.
- Security, scientific validity, performance, resource use, and reliability impact have been reviewed with evidence appropriate to the change.
- Requirements, documentation, contracts and traceability agree. Significant architectural changes link to an accepted ADR and no undocumented scope expansion occurred.
- Reproducibility manifests and input versions accompany scientific results. Where evaluation concerns known defects, evidence includes clean controls, false alerts and limitations.

A feature can meet these criteria before production readiness. Production readiness additionally needs its own operational, security, capacity, recovery and deployment review and approval.
