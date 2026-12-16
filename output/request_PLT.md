# Audit evidence request: Platform and Infrastructure

9 items. Send each once; it is reused across frameworks.

## EV29: Network and firewall configuration with diagram

Needed as: config

- SOC 2 CC6.6 (SOC-028): Provide firewall rules and the network diagram

## EV30: Encryption in transit configuration

Needed as: config

- HIPAA 164.312(e)(1) (HIP-028): Show ePHI is protected in transmission
- ISO 27001 A.5.14 (ISO-012): Show information transfer is protected
- SOC 2 CC6.7 (SOC-029): Show TLS is enforced for data in transit

## EV31: Encryption at rest and key management configuration

Needed as: config

- HIPAA 164.312(a)(2)(iv) (HIP-024): Show ePHI is encrypted at rest
- ISO 27001 A.8.24 (ISO-043): Show how cryptography and keys are managed
- SOC 2 CC6.1 (SOC-021): Show production data stores are encrypted at rest

## EV32: Backup configuration and job results

Needed as: config

- HIPAA 164.308(a)(7)(ii)(A) (HIP-012): Show retrievable copies of ePHI are created
- ISO 27001 A.8.13 (ISO-040): Show backups run as scheduled
- SOC 2 A1.2 (SOC-044): Provide backup settings and success logs

## EV33: Restore and disaster recovery test

Needed as: record

- HIPAA 164.308(a)(7)(ii)(D) (HIP-015): Show contingency plans are tested
- ISO 27001 A.5.30 (ISO-024): Show ICT readiness for continuity was tested
- SOC 2 A1.3 (SOC-045): Provide the latest recovery test results

## EV34: Business continuity and DR plan

Needed as: document

- HIPAA 164.308(a)(7)(ii)(B) (HIP-013): Provide the disaster recovery plan
- HIPAA 164.308(a)(7)(ii)(C) (HIP-014): Provide the emergency mode operation plan
- ISO 27001 A.5.29 (ISO-023): Show security is maintained during disruption
- SOC 2 CC9.1 (SOC-040): Provide plans for handling business disruption

## EV35: Capacity and availability monitoring

Needed as: config

- SOC 2 A1.1 (SOC-043): Show capacity is monitored with thresholds

## EV36: Hardening baseline and configuration drift report

Needed as: config

- ISO 27001 A.8.9 (ISO-039): Provide configuration baselines
- SOC 2 CC7.1 (SOC-032): Show configuration drift from baselines is detected

## EV52: Data integrity controls: database write permissions, versioning and change audit

Needed as: config

- HIPAA 164.312(c)(1) (HIP-026): Show ePHI is protected from improper alteration
