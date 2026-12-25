# Patient-experience criteria for procurement

- Record: `procurement-patient-experience-criteria`
- Type: practice
- Review: not yet reviewed
- Verification: unverified
- Learning views: synthesis
- Captured: 2026-12-10
- Updated: 2026-12-16
- Licence: CC-BY-SA-4.0
- AI assistance: Claude Code (Claude): read the OCC criteria page and research catalogue at the maintainer's request and drafted this record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/procurement-patient-experience-criteria/>

## Summary

A draft set of procurement criteria from Open Care Commons (OCC), the maintainer's own discussion-draft project, for buying digital health components on evidence of a representative care journey rather than a feature list. It sets 11 pass-or-fail gates, including assisted access without a smartphone or account, information reuse between teams, referral and result follow-up, correction with version history, separate and revocable caregiver access, outage fallback and essential tasks that work with AI turned off. It adds nine demonstration scenarios run with synthetic data, evaluation rules that forbid a single aggregate score, exit and continuity clauses, and a list of things not to require, such as a named product or a single central database.

## Notes

The principle. Buy evidence of a care journey, not features: a supplier that can show continuity, correction, delegation and assisted access is treated as safer than one that reports a portal feature but cannot show what happens when information is missing, conflicting or unavailable. Accessibility is a gate, not a score booster, set at WCAG 2.2 AA for interfaces, ATAG-informed authoring and usable assisted routes, and a critical safety, privacy or accessibility failure cannot be offset by a high technical score.

The gates. Each gate names the evidence to require: complete intake and a results discussion by phone or in person without a smartphone or account; a transfer between two teams showing what had to be re-entered and why; a referral with a named owner, traceable status and escalation when no one responds; reviewed and unreviewed result status with escalation of critical results; a correction request with review, decision, version history and downstream reconciliation; caregiver delegation with separate credentials, scoped access, revocation and denial of unrelated access; an access history with purpose and a route to report misuse; manual fallback during an outage without lost or duplicated records; patient-reported information with provenance kept separate from clinical interpretation; records and outstanding actions that survive a component replacement, with rollback; and essential tasks that work with AI disabled and no silent AI writes.

How to evaluate. Use the same synthetic scenario for every supplier, observe the journey with clinical, patient, caregiver, privacy and accessibility reviewers, and measure time, steps, accounts, anxiety and assistance for patients and caregivers, not only institutional efficiency. Record what was unavailable or withheld rather than treating missing data as a pass, distinguish a delivered message from a completed clinical action, publish gates, failures and exceptions, and require the same evidence from incumbents and new entrants. Contract clauses cover terminology and content licences, export of local dictionaries, mappings, value sets and audit history at exit, named responsibility for follow-up states, accessibility remediation, continuity during replacement and failure reporting. Patient participation should not be required without compensation, accessible materials and interpretation.

Where the evidence is. OCC links five of the eleven gates to research items. The sources behind them that this node has read are recorded separately: the ASTP/ONC 2024 portal brief and ITU-T F.780.2 for assisted access, the treatment-burden Perspective and the Catalonia retrospective for information reuse, the patient-reported note errors study for correction, and the two caregiver proxy-access papers for delegation. OCC also links Goondir's Indigenous-led virtual health study to the delegation gate, a connection the study itself does not make. Referral accountability, access transparency, outage fallback, patient-reported provenance, replacement continuity and AI independence have no research item in OCC; they are design judgements, and the open questions OCC lists (which gates apply in low-resource settings, how to select and pay patient reviewers, what minimum evidence a first deployment needs) remain open.

Why this is a practice record. These are proposed criteria, not tested ones: no procurement is known to have used them, and the gates have not been piloted with suppliers. They are useful to this node's procurement series as a worked example of making accessibility, assisted access and exit gates rather than weighted scores.

## Sources and positions

- [Patient-experience criteria for procurement](<https://github.com/mgifford/occ/blob/main/docs/procurement/patient-criteria.md>)
  - Open Care Commons draft of 2026-12-04: functional requirements, not a product shortlist, and not legal advice. Eleven mandatory gates (OCC-PATIENT-R001 to R011) with the evidence to require, accessibility as a gate at WCAG 2.2 AA, nine demonstration scenarios, evaluation rules, contract clauses, things not to require and open questions. OCC describes itself as an independent discussion draft (v0.3), not an official initiative of any referenced organisation. Content CC BY-SA 4.0.
  - Revision: Commit 02f6cb3 (2026-12-09); checked 2026-12-10
- [OCC research catalogue](<https://github.com/mgifford/occ/blob/main/data/research.json>)
  - Ten research items, each linked to one OCC requirement. Five of the eleven patient gates (R001, R002, R004, R005 and R006) have items; R003 and R007 to R011 have none. Several items carry bibliographic errors, recorded in the node's records for those sources.
  - Revision: Commit 02f6cb3 (2026-12-09); checked 2026-12-10

## Related records

- [health-procurement-accessibility-ai](<https://mgifford.github.io/oln/records/health-procurement-accessibility-ai/>)
- [procurement-open-practice](<https://mgifford.github.io/oln/records/procurement-open-practice/>)
- [govstack-procurement](<https://mgifford.github.io/oln/records/govstack-procurement/>)
- [health-caregiver-proxy-access](<https://mgifford.github.io/oln/records/health-caregiver-proxy-access/>)
- [health-patient-portal-access-2024](<https://mgifford.github.io/oln/records/health-patient-portal-access-2024/>)
- [health-patient-reported-note-errors](<https://mgifford.github.io/oln/records/health-patient-reported-note-errors/>)
- [health-treatment-burden-measures](<https://mgifford.github.io/oln/records/health-treatment-burden-measures/>)
- [health-telehealth-accessibility-itu](<https://mgifford.github.io/oln/records/health-telehealth-accessibility-itu/>)
- [health-catalonia-health-it-retrospective](<https://mgifford.github.io/oln/records/health-catalonia-health-it-retrospective/>)

## Next steps

Ask a second reviewer, not the maintainer, to approve this record. Pilot two or three gates, such as assisted access and caregiver revocation, in a real or mock procurement, and record what suppliers could and could not demonstrate.

## Cite this record

Mike Gifford. "Patient-experience criteria for procurement." Mike Gifford \| Open Learning Network, 2026-12-16. https://mgifford.github.io/oln/records/procurement-patient-experience-criteria/

Stable identifier: `procurement-patient-experience-criteria`
