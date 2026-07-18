# hts-e2e-vuln
Controlled deliberately-vulnerable app for end-to-end ASPM pipeline validation.
Known findings: SAST (SQLi, cmd injection, weak hash, hardcoded pw), SCA (vulnerable deps),
IaC (Dockerfile misconfig), Secret (example AWS keys / fake tokens). Not for production.
