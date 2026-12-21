# Working on AOPS

Read [README.md](README.md), the [project plan](PROJECT_PLAN.md), [METHOD.md](METHOD.md), the relevant topic and current GitHub work before editing. Select a bounded decision, check active ownership and name the evidence that would change the answer. One integrator owns shared files and the generated index.

Use only public references and synthetic examples. Submit only original material you have the right to share under [MITNC-1.0](LICENSE); preserve third-party terms and attribution. Keep raw transcripts, personal context, private system details, internal URLs and credentials out of commits, issues and pull requests. For owner-authorized new original public projects, follow the [default licensing decision](updates/contributions/2026-12-19.md#c20261219-34--operations--choose-mitnc-10-by-default-for-new-original-public-projects); verify ownership and compatibility before publication. AOPS makes research recommendations. Changes to another project or a live system need that project's authority.

For recurring findings and owner contributions, follow the [dated update format](updates/README.md). Add a self-contained file under the assigned stream. Search discovers it directly. Public-safe paraphrases of explicit owner contributions are permitted. Do not publish private context or convert inferred preferences into instructions.

For planning reviews, check [decisions](DECISIONS.md) against the latest inputs and outcomes. Route new owner contributions, check unresolved work and update the current queue. Leave automatic intake independent of this review.

For changes to the founding catalogue, edit the topic pages under `evidence/` and regenerate their index with `python3 kb.py --build`. Preserve IDs. Compare new claims with existing ones by meaning and source. Label reported outcomes, limitations, proposals and local results separately.

For a writer with only repository access, check the dated file against the format and existing entries, stage it on a dedicated branch, and verify the AOPS checks on its pull request before merging to main. Verify the saved contents and main-branch check after publication. Do not publish a dated file directly to main merely because its text looks valid; see the [publication gate](updates/README.md#safe-publication-and-replay). In a working tree, run `python3 kb.py --check`, `python3 -m unittest discover -s lab -v` and the relevant reproduction commands. Inspect rendered links, evidence attribution and the proposed diff. Report the result, limitations and unresolved decision. Stop at the agreed boundary.
