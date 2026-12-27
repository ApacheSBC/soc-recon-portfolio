# Reconnaissance and DNS exposure review

**Case reference:** SOC-RECON-2026-04 (portfolio reference assigned retrospectively)  
**Original exercise:** April 2026  
**Retrospective:** 25 December 2026  
**Disposition:** Educational assessment; no confirmed security incident, no live re-test.

## 1. Scope and evidence standard

The original notes and screenshots document a Kali Linux exercise involving registration and DNS lookups, a direct connectivity check, and public third-party information sources. The named demonstration domain was `example.com`. This was not a purely passive exercise: ping sent traffic directly to the target, and DNS queries and third-party tools involved external services.

The historical material also includes an search-engine result outside the named domain and visits to people-search websites. This is a scope and privacy concern, not proof of permission to investigate third parties or a reportable incident. The retrospective does not reproduce the search technique, search-result links, sensitive snippets or personal data. No target, directory or external service was queried during the retrospective; no claim is made about prior authorisation beyond the archived exercise record.

Evidence labels refer to the [inventory](evidence-index.json). Findings describe observations from the historical notes and captures; they do not represent fresh measurements. Confidence describes the quality of that archived evidence, not the current security of the domain.

## 2. Analyst assessment

| ID | Historical observation | Confidence / interpretation | Recommended action (hypothetical SOC workflow) |
|---|---|---|---|
| F01 | Registration capture records creation in 1995, Cloudflare nameservers, several prohibited-change statuses and signed delegation. E05A–E05B. | Higher confidence in the captured fields; dates and delegation can change. Signed delegation is not proof that every response validates. | Confirm registration dates and DNSSEC validation through approved procedures if relevant to an actual investigation. |
| F02 | Notes report an interface check, successful ping, saved output and multiple resolved addresses during the exercise. E02–E04, E06A–E10. | Moderate; multiple answers can reflect distributed hosting, resolver variation or different observation times. They do not prove load balancing or an origin address. | Record query time, resolver, observed record and TTL; correlate with approved inventory and telemetry. |
| F03 | Original notes interpret an MX response as no email service and report NS/SOA information plus third-party SPF/DMARC indicators. E06A–E10, E17–E18. | Moderate; confirm whether the exact MX exchange is a null-MX record. An absent MX does not categorically rule out mail; observed mail policy strings do not prove mail flow or enforcement. | If in an authorised case, verify exact authoritative records and operational mail evidence; avoid policy conclusions from a third-party snapshot alone. |
| F04 | Scoped search screenshots reported no results for two example-domain queries. E11–E12. | Limited to those historical queries and the index at the time. This does not demonstrate absence of exposed content or login pages. | Treat search visibility as a lead; use approved asset inventory, configuration review and reporting routes. |
| F05 | An archived search result fell outside the stated domain scope; E13 is a replacement marker, not the original screenshot. | The result is excluded from the assessment; the marker does not establish ownership, access, exposure, compromise or exploitation. Do not pursue it. | Stop investigation outside scope, restrict evidence, and escalate through an authorised private channel if applicable. No notification or remediation is claimed to have occurred. |
| F06 | The notes describe a third-party site report showing Cloudflare-related hosting and technology indicators. E14–E20. | Moderate for a historical third-party snapshot; no independent proof of origin concealment, tracker absence, overall hardening or present configuration. | Correlate with authorised asset records and independently verified configuration evidence before assigning risk. |
| F07 | People-search tools were visited; the notes report inaccessible or paywalled features and browsing public directory information. E21–E23. | Limited; homepage and loading-screen captures do not establish identity verification, personal-data processing authorisation, or a successful investigation. | Do not pursue individuals without a legitimate, approved purpose. Collect only necessary data and observe retention and privacy rules. |

## 3. Triage and escalation

The case is a historical learning exercise. No validated vulnerability, impacted account, compromised host, malicious actor, exploitation or incident severity was established. No confirmed incident disposition can be inferred from DNS, connectivity or search snippets alone.

In a real SOC queue, separate an out-of-scope lead from routine reconnaissance records. An analyst should record time and source, preserve minimum necessary evidence under access controls, validate ownership through authorised channels, and escalate the lead without contacting unrelated parties or accessing restricted information. For this portfolio, the lead is documented only as an unverified scope deviation and remains outside any active investigation.

## 4. Controls and limits

- Record authorisation boundaries before active queries or third-party investigations.
- Distinguish an observed field from a conclusion; avoid overstating null results or third-party estimates.
- Retain original evidence only under appropriate access and retention rules. Public screenshots can reveal local metadata and browser/terminal context.
- Use redacted or synthetic material for portfolio presentation. Original historical repository versions may still be accessible; redaction of a current file does not erase Git history.
- No live lookup, attribution, mail-flow test, incident closure or third-party notification was performed in preparing this retrospective.

## 5. Interview talking points

Explain why a DNSSEC status string differs from validating a signed response; why multiple A records do not alone prove load balancing; why a null MX must be distinguished from absent MX; why a search-engine miss never proves a negative; and how to escalate an out-of-scope exposure lead without reusing or publishing the material.

The structured [finding register](findings.json) and [evidence inventory](evidence-index.json) make this reasoning traceable. The original source documents are historical references, not statements of present infrastructure security.
