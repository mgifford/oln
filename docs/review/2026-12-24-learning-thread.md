# Public-source walkthrough: the EHRcon/GDHF -> OCC learning thread

Date: 2026-12-24. Scope: the learning views and thread added for #157.

This is a walkthrough for a reader who has only the public site, not the working tree.
The thread is editorial navigation over approved records. It is not an experiment result
and does not show that OCC has tested or adopted a terminology server.

## Follow it from the public output

1. Open `learning-threads.html` and the thread "From EHRcon and GDHF to OCC's terminology
   layer". Every step links a record page; open each record and its JSON or Markdown form.
2. Start with `ehrcon26-summary`. Its sources go to the published EHRcon26 event page and
   programme. The page says the positions are reported positions, not OLN checks.
3. Compare `gdhf-2026-ohs-foundation-session` with the GDHF agenda data it cites. The
   session introduces the Open Health Stack Software Foundation; it does not evaluate
   OCC.
4. Open `health-standards-map`, a GDHF-linked question about what each health standard
   starts from. It is a draft editorial map, not a settled comparison.
5. Open `openehr`. Its sources go to openEHR International and the specifications home.
   Read its verification state and note: it is a source-linked explanation, not a
   conformance result.
6. Open `occ-terminology-architecture`. Its sources include OCC's repository, its building
   blocks data and its software catalogue. The record asks whether OCC's required
   terminology operations can be met by OCL, Snowstorm or both; it does not answer that
   question as a finding.
7. Open `ehrbase`. It is an implementation candidate (an openEHR server), linked to the
   openEHR specification and OCC's software catalogue. The catalogue records no formal
   conformance assessment; do not treat the link as one.
8. Open `attributed-learning-lesson` and `practice-version-the-tool`. These are method
   lessons, not health claims. The practice is partially verified and says which axe-core
   version it was checked with.
9. Use the "Try next" link on the thread to return to the open question. The concrete
   check named there is not yet an observed result in OLN.
10. On `learning.html`, follow the four learning views and the Unclassified explanation.
   A record can be in more than one view; absence from a view is not "unclassified".
   A topic, an event and `rounds.html` apply the same grouping to their own records.

The two pending records added in this phase are not in the public output until a person
approves them: `occ-terminology-evidence-question` and
`learning-thread-evidence-lesson`. They must not be cited from the public thread until
that happens.

## Reviewer prompt

> Using the exact candidate commit, inspect only the built public site and the linked
> public sources first. Trace: the EHRcon26 and GDHF records -> openEHR -> OCC's
> terminology question -> EHRbase -> the separate method lesson. For each step quote the
> source URL and revision, state whether the claim is a source position, a design choice,
> an observation or OLN's suggested explanation, and say what the record's review and
> verification labels allow a reader to conclude. Check that the thread, the learning
> views and the research-round view never show a pending, rejected, team or private
> record. Re-run the tests and the build. Report pass/fail/unknown for each link and
> claim, and list any missing evidence or statement that overclaims. Do not self-approve.
