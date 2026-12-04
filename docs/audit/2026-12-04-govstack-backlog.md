# GovStack backlog after the first milestone

Date: 2026-12-04. Ordered by value to OLN readers, not by size. Nothing here is scheduled;
each item is a reviewable change.

## Review (people)

1. Review the six pending GovStack records and the typed-relation changes (ADR 0020, ADR 0021).
   They are listed in `docs/HUMAN-TODO.md`.
2. Decide whether relation subjects (`subject_url`) are the right way to map products to
   specifications, or whether OLN should hold records for products instead.

## Ask GovStack (through its own channels)

Items 3 to 8 are drafted as issue text, not filed, in `docs/audit/2026-12-04-govstack-questions.md`.

3. What the compliance list's status codes mean, and whether it is meant to be public.
4. Whether 23Q4 and 2.0 are the same Digital Registries release, and which "latest" is right
   for the eight building blocks where the sources differ (`govstack-building-blocks` lists them).
5. Licences for govstack-process, specification-framework, govstack-registry, transition-specs,
   cfr-architecture and govstack-skills.
6. Whether ARCH-ADR-7's "closed" means accepted, and where the meta-specification lives.
7. Whether the MCP server's feedback tool is meant to be offered to agents, and whether a
   version filter can be added.
8. Whether a machine-readable version manifest will be published (Open Care Commons asks the
   same).

## Tooling

9. `repo-inventory`: per-repository latest release and default-branch protection, one request
   each, with ETags; a `github-org` source type in `check-sources` so an organisation can be
   tracked like a repository.
10. A small command that rebuilds the building block map from the transition metadata, the
    version-history pages and the compliance list, so the map is reproducible and its changes
    are diffs.
11. Track the compliance list with a content hash, without storing product logos or anything
    beyond the fields the map uses.
12. Show incoming relations on a record's card (the graph already has them).
13. Probe the Calibrate MCP server named in the AI evaluation record, the same way.

## Content

14. Records for products that recur across OLN (DHIS2, OpenCRVS, MOSIP), if reviewers prefer
    records to relation subjects.
15. Relations for MOSIP, OpenCRVS, OpenSPP, X-Road and RapidPro once their own addresses are
    verified from the drafting environment.
16. Test the health hypotheses, starting with collective consent in GovStack Consent 1.3.
17. Read the GovSpecs 2.0 strategy PDF and GovStack's answer on the Digital Public Goods
    Alliance.
18. A staged update to the approved openIMIS record adding its self-assessment, and to the
    WHO DPI-H record noting its citation of the Information Mediator.

## Federation

19. If GovStack or Open Care Commons publish an OLN-compatible federation bundle or manifest,
    import it as pending proposals (docs/FEDERATION.md). Do not proxy or mirror GovStack's MCP
    server; point to it.
