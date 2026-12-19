# Evidence policy and coverage

## Scope of the first edition

**Cutoff · 19 December 2026.** The [catalogue](evidence/README.md) reconstructs relevant findings from podcast monitoring and follow-up research. Inputs included earlier and later report histories, an October alert ledger, a dated journal covering subsequent reports, the latest task result, and searches by day, speaker and claim. The operating guides also draw on engineering decisions, the recurring harness briefing, agent tooling notes, public research and lessons from supervised projects. These other inputs inform the guides without being counted as additional podcast episodes.

The unit is a **claim that changes a decision**. One interview can support several distinct findings. A repeat on another show counts once unless it supplies new evidence, a changed outcome or a correction. Interview records include discussions, episode notes and public transcripts. Talk records cover conference and keynote material. Follow-ups include papers, engineering articles, software, disclosures and independent reporting. Some replace a weak recap with an original study. A follow-up does not imply that the speaker performed the study.

Dates refer to the episode or the linked publication unless the locator specifies a report date. A source can predate its discovery. Report retrieval covered 17 October through 19 December. **Coverage is incomplete.** No continuous export was available. In particular, the historical journal yielded no confirmed new agent-operations entries for 21 November through 4 December. Some publications dated within that interval were recovered through later reports. Missing records cannot establish that a period was quiet.

Earlier financial, hardware and industry material was included only where it affected a concrete decision about operating agents. For example, an inference availability claim can motivate a failover test. A data-center ballot tally alone cannot. Private identities, access details, session logs and internal report URLs are excluded.

## Daily briefing review

The [daily review](updates/daily/README.md) covers the separate daily research briefing from 16 September to 19 December 2026. We reconstructed the topics from dated assistant reports and excerpts, an earlier alert ledger, 180 candidate claims in a later journal and the latest report. A reserved claim can establish subject matter without proving delivery. Run status alone cannot establish content. We checked public evidence for retained claims and separated technical follow-ups from the original reports. Some links point to abstracts, release notes or evidence published after a briefing. Do not treat those later results as known on the date of the initial report.

For current intake, search all streams by claim. A later report with stronger evidence should point to the earlier record. Preserve independent findings from the same source when they support different decisions.

## Read the labels literally

| Label | Meaning | Permitted use |
| --- | --- | --- |
| Source checked | Public material was inspected for the attribution or underlying result. This can be a transcript, publisher notes, a technical source or secondary reporting. | Cite at the strength of the named source. A demonstration remains a demonstration. |
| Disputed detail | A specific detail in an earlier account is absent from, or conflicts with, the located evidence. | Preserve the correction and exclude the disputed detail from estimates. |
| Reported | A historical lead has a public locator but the decisive detail remains unresolved. | Investigate. Do not use it as a measured result. |
| Test | An AOPS proposal for checking transfer to another workload. | Run only in an authorized setting with an explicit baseline. |

A source check does not certify every figure independently or imply full audio access. Peer review, version, sample, benchmark, selection effects, conflicts of interest and missing denominators matter more than the speaker's prominence. The research guides are a selective technical review, with no claim to systematic literature coverage.

## What earns a place?

1. **Name a decision.** Which choice could change? What is the best simpler alternative? An impressive scale figure alone is insufficient.
2. **Trace the claim.** Identify the original speaker or investigator, dated artifact, relevant passage and exact population. Distinguish stated fact, estimate, forecast, interpretation and proposal. Check units, comparison periods and who selected the sample.
3. **Look for disconfirmation.** Prefer controlled contrasts, independent outcome checks and reproducible artifacts. Keep a useful negative result even when it makes a favored method less attractive. Do not pool incompatible workloads.
4. **State the transfer boundary.** What must be true locally? What could explain the result besides the proposed method? What observation would reverse the decision?
5. **Choose a disposition.** Use as background, investigate, run a bounded pilot, recommend for a specified workload, or retire. A pilot needs a baseline and stop rule. A recommendation needs results, version, owner, limits and a reversal condition. Adoption belongs to the receiving project.

### Three editorial decisions

- [Ramp P082](evidence/economics.md#p082) supports measuring the long tail of spending. The specific attribution of 29% to a reviewer is excluded from cost estimates.
- [Factory P118](evidence/delegation.md#p118) and [P136](evidence/delegation.md#p136) report different Workstreams shares. Recording periods and population definitions are insufficient to infer a growth rate. The share of work passing through software also says little about independent merge authority.
- [Anthropic P053](evidence/verification.md#p053) and [P134](evidence/verification.md#p134) concern the same migration. The earlier account describes traffic comparison and CPU use. The later one adds evidence about test quality. Treat these as two observations of one project.

## Maintain the record

The eight topic pages are canonical for the founding catalogue. Ongoing [dated updates](updates/README.md) are canonical in their own streams. Use the source-specific date and ID rules there for new material. These additions are indexed at search time. A subsequent correction links its predecessor. Record owner ideas separately from external evidence.

For edits or historical additions to the founding catalogue only, follow these rules. Use the next unused P number once, even when backfilling an older source. Copy one existing section, preserving its field ordering and single-paragraph claim, limit and test. Include a stable public URL and a segment or section locator where available. For a correction, preserve the ID and explain the changed evidence. For a distinct later result, add a new record and link both.

Run `python3 kb.py --build --check` after editing and review the generated index. The checker validates the record format, date syntax, duplicate identifiers, identical claim–source pairs, catalogue freshness, public link syntax and relative links. It cannot verify factual accuracy, external availability, semantic duplicates or privacy. Review those separately before publication.

## Weekly review and continuous checks

The [weekly review](updates/harness/README.md) records the decisions recovered from each Friday report and links to overlapping material already captured in the guides. New evidence that changes a decision should also update the earlier guide or finding with a link to the qualification. An earlier claim can remain useful evidence of what was reported at that time.

The [read-only GitHub check](.github/workflows/check.yml) runs the catalogue validator and offline tests on pull requests to main and pushes to main. A push check is retrospective. Inspect sources and remove private data **before** publication. The validator checks slot dates, explicit source years, repeated finding text across updates and the founding catalogue, known private link forms, and local link targets. It cannot prove that a paraphrase is new, identify every disclosure, or certify that an external page is available and supports a claim. The counts are observations of records present, never proof of missing or delivered reports.
