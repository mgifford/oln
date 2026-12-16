# Individual-centred data governance: a synthesis across standards and care relationships (16 December 2026)

**Draft research synthesis. Not a finding, not a health authorization framework.** It connects
existing OLN records and new pending standards records. Every statement rests on the cited
records; none was independently verified for this report. [health-caregiver-proxy-access]
[individual-data-governance-lifetime]

## The central distinction

Continuity of information is not continuity of authorization. A person can keep a record
across services, countries and time while the authority to read or use it changes with a care
relationship, a purpose, an institution or a law. FHIR Consent expresses a decision;
AuditEvent records an event; Provenance records lineage; SMART App Launch authorizes an
application. Each answers a different part of the question. [fhir-consent]
[fhir-audit-event] [fhir-provenance] [smart-app-launch]

A former care provider should not gain access to information created after the relationship
ended merely because the provider still holds an identifier or a copy. The same question
applies outside health: a school, employer or public service may hold information about a
person after the relationship that justified holding it has changed. [individual-data-governance-lifetime]
[individual-data-authorization-location]

## What the standards specify

FHIR Consent is a health-specific resource that records a consumer's choices, or choices made
on their behalf, about identified uses. IHE's Privacy Consent on FHIR profile narrows consent
handling to a document-sharing exchange context and explicitly does not cover every consent
use case. The former is a data model; the latter is a profile with its own bounded scope.
Neither alone enforces access across independently operated systems. [fhir-consent]
[ihe-privacy-consent-on-fhir]

SMART App Launch specifies how a user-facing client discovers authorization capabilities and
obtains scoped access through launch patterns and backend services. It is an authorization
protocol, not a consent policy or a legal basis. A token within a scope is not proof that the
person whose record is accessed authorized that use. [smart-app-launch] [individual-data-purpose-time-limit]

ODRL is a general policy expression model with permission, prohibition and duty rules. It can
express a constraint such as a time limit or a permitted action, but it does not enforce the
policy or propagate revocation. Verifiable Credentials describe claims made by an issuer,
held by a subject and presented to a verifier; their mention of revocation registries does not
mandate one cross-system revocation mechanism. [odrl-information-model]
[w3c-verifiable-credentials-2] [individual-data-revocation-propagation]

Solid connects specifications for permissioned access to externally stored data, including
WebID identity, Solid-OIDC authentication and Web Access Control. It is a Draft Community
Group Report, not a W3C Standard. Its separation of storage and access is relevant, but it is
not a health record standard or a complete distributed authorization system. [solid-protocol]
[individual-data-authorization-location]

The WHO Global Digital Health Certification Network is a trust network for verifying health
documents and certificates across borders, with WHO as a trust anchor. It supports
verification of documents, not an ongoing individual permission that changes with a care
relationship. [who-global-digital-health-certification-network]
[individual-data-conflicting-laws]

## What remains unresolved

Inspection and management by a person depends on a view across holders that no single
standard provides. Caregiver proxy research shows that when a usable proxy route is missing,
people share credentials, and the helper then sees more than the intended scope. [individual-data-inspect-manage]
[health-caregiver-proxy-access] [individual-data-delegation-change]

Revocation, copies and retention are separate problems. A revocation that cannot reach an
earlier copy is not deletion, and statutory obligations or professional record retention may
limit what can be removed. Consent is not the only legal basis for processing personal
information. [individual-data-revocation-propagation] [individual-data-purpose-time-limit]
[fhir-provenance]

Rights processes that require a personal device, reliable connectivity or a high level of
literacy exclude people. Accessible controls, plain language and assisted routes are part of
the governance question, not an optional interface layer. [individual-data-access-without-devices]
[individual-data-accessible-privacy-controls] [individual-data-cognitive-burden]

Collective and Indigenous data sovereignty is not reducible to a set of individual consents.
OLN's existing fit test records that openEHR models access control as an EHR-wide setting
whose rules are supplied by implementation, and that it has no concept of a Nation or
community as the data authority. [individual-data-collective-sovereignty]
[openehr-data-sovereignty-fit] [indigenous-data-governance-standards]

## Limits of this synthesis

The standards records are pending and were drafted from specification pages read by an AI
agent. No implementation was run, no legal analysis was performed, and no person with lived
experience, a clinician, a records manager or an Indigenous authority reviewed the thread.
The records distinguish what a specification states from OLN's reading of what it does not
state; the latter is an interpretation for review, not a finding. [gdhf-knowledge-hub-overview]
[individual-data-governance-lifetime]
