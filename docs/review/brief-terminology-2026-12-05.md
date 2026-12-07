# One-page brief: terminology cluster

Thirteen pending records; five decisions. Full detail is in
[the terminology packet](terminology-2026-12-05.md).

## The five decisions

1. **CIEL licence.** The summary says “licensed CC BY 4.0”; the verification note says the older
   OCL wiki non-commercial wording is unresolved. **Recommendation:** do not approve the current
   summary. Amend it to “DPGA states CC BY 4.0; an older OCL wiki page states non-commercial
   conditions; unresolved” and then approve. This is a wording decision, not a new licence
   finding.
2. **OCL FHIR version.** The summary says R4B; a claim cites the QA CapabilityStatement’s 4.0.1.
   **Recommendation:** make the artefact explicit — “the FHIR IG is R4B; the QA
   CapabilityStatement declares 4.0.1” — then approve. Do not pick one number for both.
3. **OCL and Snowstorm.** “Complementary, not interchangeable” is the record's conclusion.
   **Recommendation:** approve with the limitation that the comparison is documentation and a
   CapabilityStatement, not a live operation test. Keep “no evidence of a direct production
   integration” scoped to what was searched.
4. **OCC terminology layer.** `occ-terminology-architecture` asks whether OCL, Snowstorm or both
   can meet OCC's needs. **Recommendation:** approve it **as an open question**, status `open`.
   Do not answer it in this pass.
5. **GDHF attendance.** Check that no record claims OCL, CIEL, Snowstorm or SNOMED International
   attended GDHF 2026. **Recommendation:** if none does, approve the cluster; if one does, correct
   it first.

## Order

CIEL → OCL version → OCL/Snowstorm → OCC question → GDHF attendance → the remaining records.

Do not approve all 13 in one step. Five decisions, then the records that depend on them.
