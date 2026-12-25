# Language data for health and humanitarian work: CLEAR Global and Mozilla Common Voice

- Record: `language-data-clear-global-common-voice`
- Type: resource
- Review: not yet reviewed
- Verification: unverified
- Learning views: domain, ai
- Captured: 2026-12-04
- Updated: 2026-12-12
- AI assistance: Claude Code (Claude): read the pages, guide and statistics, computed the Common Voice figures and drafted the record; did not verify or approve it
- Snapshot: `4200ca9f8f54.355e7acde05f`

Canonical page: <https://mgifford.github.io/oln/records/language-data-clear-global-common-voice/>

## Summary

CLEAR Global (formerly Translators without Borders) argues that data on people's languages matters as much as data on age and gender, and its guide gives four survey questions that include sign language and Braille. An evaluation it commissioned in 2025 found many of its language technology pilots ended at handover, so it will focus on open datasets for low-resource languages. Mozilla Common Voice's statistics show how uneven open speech data is: 63% of its validated hours are in ten languages. Its datasets have been available only through Mozilla Data Collective since October 2025.

## Notes

Recorded on 4 December 2026 from four links the maintainer shared. CLEAR Global's pages and guide were read in full. Common Voice's site is a JavaScript application, so its figures come from the project's public statistics endpoint, and the distribution change comes from its Hugging Face dataset card.

CLEAR Global. It says it helps people get vital information and be heard, whatever language they speak. It reports a community of over 200,000 linguists in 148 countries, programmes and partners in over 80 countries and over 220 languages, and language services in over 200 language pairs. It used to be called Translators without Borders, which remains its largest division. Its home page says about 4 billion people speak a marginalised language and that just 17 languages dominate digital content.

CLEAR Global's evaluation of its own language AI work. In June 2025 it commissioned an independent evaluation of its language technology, summarised in a post of 20 August 2025. The evaluation's strengths were high-quality data collection for under-resourced languages (naming the partner Digital Umuganda), reach through more than 100,000 linguists on the TWB Platform, and project coordination. It found three things to refocus. CLEAR Global should use industry-standard models and contribute its datasets to improve them. It should stop spreading itself across app development, model training and server hosting. And it should plan for sustainability before development, because many projects ended after the pilot phase, often because of funding priorities and limited ways to hand them over to local partners. Its stated priorities are open, ethical, well-documented datasets for low-resource languages, 'optimized for platforms like Hugging Face'. It will also open its TWB Voice collection tool to partners and communities, and involve its linguists in evaluating, rating and validating AI. The post does not link the evaluation report itself.

The language data guide. 'Five easy steps to integrate language data into humanitarian and development programs' (three pages, March 2024) starts from the premise that data on people's languages matters as much as data on their age and gender. The steps are: use existing language data; ask four questions where it is safe; base communication on data broken down by language; use the data to decide which language skills programme roles need; and monitor outcomes by main language, so that speakers of marginalised languages are not left behind. The four questions ask for the main language at home, the preferred language for written information, the preferred language for spoken or signed information, and the preferred channel. The guide says to include the locally relevant sign languages, Braille and 'none' (for people who prefer not to receive written information) as answers. It says to treat the answers as potentially sensitive data. It points to question sets formatted for ODK and KoboToolbox, and quotes Commitment 1 of the Core Humanitarian Standard on communicating in accessible, understandable formats.

Mozilla Common Voice. On 4 December 2026 its public statistics listed 451 languages, of which 298 are open for contribution and 291 have recordings. They total 42,865 recorded hours and 29,384 validated hours. Ten languages hold 63% of the validated hours, led by Pashto (3,828 hours), Catalan (3,050), English (2,807) and Kinyarwanda (2,003). English holds 9.6%. 69 languages with recordings have fewer than 10 validated hours. For languages near this forum and CLEAR Global's work, validated hours were: Luganda 438, Swahili 417, Thai 174, Bengali 50, Indonesian 35, Vietnamese 7.7, Hausa 4.4, Amharic 2, Khmer and Lao 0.3 each, and none for Tagalog, Burmese or Somali. The Hugging Face dataset card says that, from October 2025, Common Voice datasets are available only through Mozilla Data Collective.

Editorial reading, not a source claim. Language is an access issue, and the guide treats it as one. Asking about signed information, Braille and people who prefer no written information puts disabled people in the same data as everyone else, which is what accessibility needs. One caution. The guide suggests also asking another household member when the respondent has a hearing or speech impairment. That should add to the person's own answer, through an interpreter or accessible format, not replace it.

Editorial reading, not a source claim. Health AI will only be as multilingual as its data. The AI Commons evaluation work (gdhf-2026-ai-commons-day-two) and the model checks in open-health-models both call for testing in local languages. Common Voice's statistics show how uneven the base is: Kinyarwanda has more validated speech than German or French, so the gaps do not simply follow the number of speakers. Hausa, Amharic, Somali and Burmese have almost none.

Editorial reading, not a source claim. CLEAR Global's evaluation is a lesson about sustainability as much as about AI. Pilots that end at handover are the same pattern seen across digital health (see dpg-registry-health-lesson). Its answer is to concentrate on what others cannot do: community-collected data for low-resource languages.

Editorial reading, not a source claim. 'Open' needs checking here too. CLEAR Global plans open datasets on Hugging Face. Common Voice moved distribution to Mozilla Data Collective, and whether that changed the licence or the access terms was not read here. Language and voice data can identify minority communities; the guide itself calls it sensitive. Where the speakers are Indigenous peoples, their data sovereignty applies (see indigenous-data-rights-foundations).

## Claims

### CLEAR Global reports a community of over 200,000 linguists in 148 countries and work in over 80 countries and over 220 languages.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### An independent evaluation CLEAR Global commissioned in June 2025 found that many of its language technology projects ended after the pilot phase, and CLEAR Global now prioritises open datasets for low-resource languages over app development, model training and hosting.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### CLEAR Global's guide recommends four survey questions on language and communication needs, with sign language and Braille among the answers, and treating the answers as potentially sensitive data.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### On 4 December 2026 Common Voice's statistics listed 291 languages with recordings and 29,384 validated hours, 63% of them in ten languages.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


### Since October 2025 Common Voice datasets have been available only through Mozilla Data Collective.

- Claim review: unreviewed by none recorded, not dated

No reviewed evidence yet.


## Sources and positions

- [CLEAR Global](<https://clearglobal.org/>)
  - The organisation's own description: its mission, the size of its linguist community, where it works, its language services, and its former name, Translators without Borders.
  - Revision: Checked 2026-12-04
- [Our impact on language AI: a strategic evaluation and insight for the road ahead](<https://clearglobal.org/our-impact-on-language-ai-a-strategic-evaluation-and-insight-for-the-road-ahead/>)
  - CLEAR Global's summary of an independent evaluation of its language technology work, commissioned in June 2025: strengths, three areas to refocus, and new priorities. The evaluation report itself is not linked.
  - Revision: Published 2025-08-20; checked 2026-12-04
- [Five easy steps to integrate language data into humanitarian and development programs](<https://clearglobal.org/wp-content/uploads/2024/03/Language-data-how-to-guide.pdf>)
  - A three-page guide to collecting and using language data across a programme, including four survey questions with notes on sign language, Braille and sensitive data.
  - Revision: PDF created 2024-03-13; checked 2026-12-04
- [Mozilla Common Voice](<https://commonvoice.mozilla.org/en>)
  - Mozilla's crowdsourced voice dataset project. The site is a JavaScript application; no text was read from it directly.
  - Revision: Checked 2026-12-04
- [Common Voice: language statistics (API)](<https://commonvoice.mozilla.org/api/v1/stats/languages>)
  - The project's public statistics per language: recorded and validated hours, contributor counts and sentence counts. Figures in this record were computed from it.
  - Revision: Data fetched by the service 2026-12-04T00:49Z; checked 2026-12-04
- [Common Voice Corpus 17.0 (Hugging Face dataset card)](<https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0>)
  - States that, effective October 2025, Common Voice datasets are available only through Mozilla Data Collective.
  - Revision: Last modified 2025-10-24; checked 2026-12-04

## Related records

- [gdhf-2026-ai-commons-day-two](<https://mgifford.github.io/oln/records/gdhf-2026-ai-commons-day-two/>)
- [open-health-models](<https://mgifford.github.io/oln/records/open-health-models/>)
- [health-prompts-ulizallama](<https://mgifford.github.io/oln/records/health-prompts-ulizallama/>)
- [dpg-registry-health-lesson](<https://mgifford.github.io/oln/records/dpg-registry-health-lesson/>)
- [gdhf-2026-india-nha-abdm](<https://mgifford.github.io/oln/records/gdhf-2026-india-nha-abdm/>)
- [indigenous-data-rights-foundations](<https://mgifford.github.io/oln/records/indigenous-data-rights-foundations/>)

## Next steps

Read Mozilla Data Collective's terms for Common Voice and record the licence and any access conditions. Ask CLEAR Global for the full evaluation report. Find CLEAR Global's datasets on Hugging Face and check their licences and documentation. Check the TWB Voice tool's licence and whether it can be self-hosted. Look for health-specific speech or text datasets in languages with little Common Voice data. Ask how the four language questions handle people who use more than one language.

## Cite this record

Mike Gifford. "Language data for health and humanitarian work: CLEAR Global and Mozilla Common Voice." Mike Gifford \| Open Learning Network, 2026-12-12. https://mgifford.github.io/oln/records/language-data-clear-global-common-voice/

Stable identifier: `language-data-clear-global-common-voice`
