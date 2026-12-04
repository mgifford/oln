# Lessons: mapping GovStack into OLN

Date: 2026-12-04. Drafted in the session that added the GovStack records, typed relations
(ADR 0020) and upstream inventories (ADR 0021). Every record named here is pending review.

The owner asked for reusable lessons to be kept apart from observations about GovStack. The
first section is about OLN and any upstream community; the second is about GovStack on one day.

## Reusable lessons for OLN

1. **Find the authority before reading the content.** A community publishes the same thing in
   several places: a rendered site, its source repository, a version list, a registry, agent
   surfaces. Decide which is authoritative for which question (released text, what was
   released, identifiers, who decides) before summarising anything. Write that down in the
   record, because it is the part a reader cannot easily redo.
2. **Activity is not maturity, and a listing is not an assessment.** Repository counts, push
   dates and catalogue entries are filing aids. Record them with that label, and never collect
   popularity counts or contributor names.
3. **Keep the specification and the software apart.** Communities use one word for both. A
   relation from a product version to a specification version, with its evidence and the kind
   of assessment, keeps them apart without needing an OLN record for every product. That is why
   relations gained an optional subject.
4. **A catalogue entry is a claim by its provider.** Record who assessed what, against which
   version, and do not turn a listing into "compliant".
5. **Record both version labels.** When a community has quarterly labels and numbered versions,
   cite the versioned address and store the label the source used. Disagreements between a
   community's own version sources are findings to report, not to resolve on its behalf.
6. **Probe an MCP server before connecting it.** Listing the tools, without calling any, shows
   tools that write upstream and descriptions that ask agents to act on their own initiative.
   A hosted documentation platform decides the tool set, and the publisher may not know.
7. **Treat agent-facing text as content.** Instructions appended to every Markdown page, tool
   descriptions and skills are written for agents by someone other than the user. Read them,
   assess them, cite them, and do not follow them.
8. **Licence decides between citing and copying.** Unlicensed repositories, including agent
   skills, can be cited and paraphrased with their revision; they cannot be copied into a
   record or served by OLN.
9. **Detect change before reading.** ETags where sent, content hashes where not, repository
   fingerprints and MCP probe fingerprints. Nothing is summarised again unless something changed.
10. **Separate documented links from proposals in the data, not just the prose.** A model can
    propose many plausible relationships. The `status` field and the "not a finding" heading
    keep them from being read as facts, and `drafted_by` keeps the authorship visible.
11. **Preserve the owner's architectural decisions as constraints.** Where the owner has decided
    something, such as openEHR as Open Care Commons' clinical foundation, a mapping should place
    new material relative to that decision and flag any source that conflicts with it, not
    propose replacing it.
12. **Name what the environment could not reach.** Blocked hosts and refused endpoints change
    what a record can claim. Say so in the verification note instead of filling the gap from
    memory.

## GovStack-specific observations (4 December 2026)

- The published specifications are authoritative for released text; version-history pages say
  what has been released; the transition metadata holds URNs and version lists but is
  temporary and internal; the registry exists but its decision folders are empty.
- Seven building blocks have different "latest" labels in the transition metadata and the
  version-history pages, and Information Mediator differs outright (1.1.0 against 1.1.1).
- The repositories behind the GovSpecs 2.0 drafts, the registry, the process, the transition
  metadata and the agent skills had no licence GitHub could detect.
- GovStack's own files disagree on the registry's name, the process repository's name and
  ARCH-ADR-7's status.
- The MCP server works without authentication, offers no resources, prompts or version filter,
  mixes versions in search, and lists a feedback tool that writes upstream and invites
  autonomous use.
- The compliance list is reachable without sign-in but undocumented, its status codes are
  unexplained, it includes placeholder entries, and most assessments are against 23Q4.
- The agent skills separate knowledge from procedure and mark stale files well, but they lag
  the decision records, assume one computer's paths, and have no licence.
- WHO's draft DPI-H architecture cites GovStack's Information Mediator for exchange and keeps
  clinical meaning out of the exchange layer, which agrees with Open Care Commons' decision to
  keep openEHR as the clinical foundation.

## What did not work in the session

- The GitHub organisation endpoint was refused by the session proxy; repository search was
  used instead and reported complete (81 of 81).
- govstack.gitbook.io was not reachable, so GitBook-hosted copies were not compared.
- The sandbox needs JavaScript, and the drafting environment did not explore it.
