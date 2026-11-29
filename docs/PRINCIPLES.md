# Principles

Each commitment from the charter, with what it forbids in practice. When a substantial change
is proposed, name the principles it touches.

1. **Independent governance.** Each node owns its knowledge, sources, review rules, evidence
   requirements, AI policy, sharing permissions and peers.
   *Forbids:* inheriting another node's knowledge or policies by default; a mandatory upstream
   subscription.

2. **Personal implementation first.** Requirements come from real use on this node.
   *Forbids:* extracting the generic template before a capability has been used and shown to
   be needed.

3. **Two independent synchronisations.** Software updates and knowledge federation are
   separate operations.
   *Forbids:* a software update importing another community's knowledge; a knowledge exchange
   requiring identical software versions.

4. **Selective sharing.** Knowledge may be local, project, team, organization, partner or
   public.
   *Forbids:* treating the public export filter as protection for private material committed
   to a public repository; using one `visibility` value to mean two audiences.

5. **Evidence-informed.** Source assertions, interpretations, professional assessments, lived
   experience, reproducible tests and open questions are distinguishable.
   *Forbids:* presenting approval as verification; presenting automated results as
   conformance; presenting a reflection digest as a finding.

6. **Visible disagreement.** Differences are preserved, including contextual variation,
   increased specificity and genuine contradiction.
   *Forbids:* synthesising sources into one answer without recording the disagreement;
   manufacturing consensus.

7. **Open and portable.** Open standards, portable data, independent repositories, static
   publication, replaceable integrations, minimal dependencies.
   *Forbids:* a mandatory paid service; a hosting provider in the data model; a build that
   needs a network connection.

8. **Optional AI.** AI may assist discovery, organisation, comparison and reflection; it is
   never required.
   *Forbids:* a mandatory provider; sending a record marked `ai_processing: deny` to any
   provider; publishing generated text as reviewed.

9. **Proportionate resources.** Static delivery, small assets, incremental processing, no
   unnecessary always-on services.
   *Forbids:* adding a service or a scheduled job without a named consumer.

## The review boundary

A published record is the published version. Changes are staged in `knowledge/updates/`,
reviewed, and applied as a decision that appends to `review_history`. Approval and
verification are separate fields.

## Editorial state

Workflow instructions ("edit the auto-generated summary", "needs a rewrite") are not public
content. They belong in the review queue or in `summary_status`, never in a field the site
renders.
