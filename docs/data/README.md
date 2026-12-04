# DPG registry: health subset, 3 December 2026

`health-dpgs-2026-12-03.csv` is the working table behind
[`dpg-registry-health`](https://mgifford.github.io/oln/#dpg-registry-health). It holds the 95
registry records that could plausibly be read as health-related, with the registry's own
signals alongside an editorial classification.

## Columns

| Column | Meaning |
|---|---|
| `name`, `slug`, `registry_page` | The DPG and its registry detail page |
| `tier` | `A - health-specific`, `B - cross-sector, health-relevant`, or `C - SDG3 tag incidental` |
| `function` | Short role, written for this table |
| `category` | Registry field: Open Software, Open Data, Open Content, Open AI System |
| `dpg_since` | Registry `dpgSince` date; used as the addition date |
| `license` | Registry `openLicense` value |
| `health_sector` | Whether the registry's `sectors` field says `Health` |
| `sdg3_listed`, `sdg3_primary` | Whether SDG 3 appears in `sdgs`, and whether it is marked primary in `sdgRelevance` |
| `github_stars`, `github_contributors`, `github_commits_52w` | Registry-tracked GitHub metrics, summed over the repositories the registry lists; blank where it tracks none |
| `website`, `source` | Registry `websiteURL` and `sourceURL` |
| `description` | Registry description, verbatim |

## How it was made

On 3 December 2026 the registry API (`https://app.digitalpublicgoods.net/api/v1/dpgs`)
returned 259 records, matching the 259 `/r/` detail pages in the sitemap. The 60 in tier A
were classified from those descriptions and SDG-3 relevance, not from a registry field; tier B
and C were kept so the boundary is auditable. Review and expiry dates were then read from each
of the 60 detail pages.

## Caveats

- The `tier` and `function` values are editorial. Avni is multi-domain but health-dominant;
  OpenCRVS, IASO, OpenSPP and KoboToolbox are cross-sector and sit outside tier A.
- `dpg_since` may record when a record was listed rather than when it was reviewed.
- A blank expiry in the source is ambiguous: it may mean a lapsed renewal or an unset field.
  The record explains the pattern; 9 of the 60 had a future expiry on the snapshot date.
- GitHub metrics are as the registry recorded them and are not a measure of a project's health.

Underlying registry data is openly licensed by the Digital Public Goods Alliance. This
compilation is CC BY-SA 4.0, like the rest of the node's content.
