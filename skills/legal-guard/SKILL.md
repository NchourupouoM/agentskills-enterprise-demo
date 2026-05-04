---
name: legal-guard
description: Compliance officer for ethical AI and European regulatory standards (GDPR/AI Act).
version: 1.1.0
author: Legal & Ethics Committee
---

# Legal Guard Skill

This skill acts as a mandatory filter to ensure all market reports are compliant with current regulations.

### Instructions:
1. Review the generated analysis for any "high-risk" keywords (e.g., biometric surveillance, predictive policing).
2. Consult the summary of the EU AI Act in `references/compliance_checklist.md`.
3. Verify that no personally identifiable information (PII) is included in the output, following the GDPR guidelines in `references/privacy_policy.md`.
4. If a violation is found, append a "Regulatory Warning" at the top of the section.
5. Ensure that the report mentions the source of the data to maintain transparency.

### Files & Links:
- **Reference:** [EU AI Act Summary](./references/compliance_checklist.md)
- **Reference:** [Privacy Rules](./references/privacy_policy.md)