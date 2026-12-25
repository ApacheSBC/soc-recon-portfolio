# SOC Reconnaissance Portfolio

**DNS, OSINT and exposure triage | historical April 2026 exercise**

A documented reconnaissance exercise revisited from a defensive SOC analyst perspective. The portfolio demonstrates evidence handling, DNS interpretation, scope control, cautious assessment and escalation decisions. It is not a live reconnaissance service or a confirmed security incident.

[Read the case study](docs/case-study.md) · [Evidence and scope notes](docs/evidence-notes.md) · [Structured findings](docs/findings.json)

## Scenario and workflow

The original exercise used Kali Linux and the documentation domain `example.com`. It recorded registration, connectivity, DNS and third-party site-report observations in screenshots and a working Word document. This December 2026 retrospective distinguishes those historical records from current security assurances; no live queries were repeated.

```mermaid
flowchart LR
    A["Define scope"] --> B["Record historical evidence"]
    B --> C["Classify observed facts"]
    C --> D["Separate assumptions and uncertainty"]
    D --> E["Recommend SOC triage / escalation"]
    E --> F["Document evidence and limitations"]
```

| Investigation area | Defensive interpretation |
|---|---|
| Registration and DNS | Historical registration, nameserver and signed-delegation indicators; verify date and authority separately |
| Connectivity | A direct ping is active interaction; a saved output is not proof of continuous reachability |
| DNS records | Multiple answers do not prove load balancing or origin topology; inspect mail record semantics |
| Third-party site intelligence | Historical technology and email-policy indicators are leads, not proof of effectiveness |
| Search-engine results | A negative result is not proof that no sensitive material exists; stop at scope boundaries |
| Evidence handling | Preserve provenance, restrict sensitive material, and avoid reproducing unverified or sensitive material |

## Portfolio evidence

- [Case study](docs/case-study.md): findings, confidence levels, scope deviations and analyst disposition.
- [Evidence notes](docs/evidence-notes.md): explains the original report, archived screenshot collection and confidentiality limitations.
- [Evidence inventory](docs/evidence-index.json): current file paths and Git blob identifiers for traceability; one original screenshot is replaced by a clearly labelled marker. The inventory is for reproducibility, not for pursuing external leads.
- [Structured findings](docs/findings.json): a machine-readable mapping of assessment IDs to evidence.

This repository is documentation-led. It does not automate reconnaissance, identify individuals or access restricted material or claim security monitoring of real organisations. The documentation verifier is offline and checks evidence completeness, local references and integrity metadata, not the live security of the historical domain.

## Relevant skills

SOC triage · DNS record interpretation · OSINT evidence handling · Linux command-line familiarity · risk communication · scope and privacy awareness · technical reporting.

Historical exercise: April 2026. Portfolio retrospective: 25 December 2026.
