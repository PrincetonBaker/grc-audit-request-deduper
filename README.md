# Collect once: unified audit request deduper

Built for Get Hired Month, Project 15 (GRC Engineering Club).

**Job:** [Audit, Security GRC at Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5457137008)

**Requirement it proves:** run a unified audit program where evidence is collected once and reused across frameworks, and requests reach control owners once.

The company, Harborline Health, is fictional. Request wording is original and is not the text of any standard or any real auditor's list.

## Results

<!-- results:start -->
**126 requests became 51 asks across 9 owners** (first pass, not yet human reviewed)

No human corrections recorded yet.
<!-- results:end -->

## What I built

- Three sample request lists (SOC 2, ISO 27001, HIPAA) in `data/`
- A shared evidence catalog with one owner per item
- An AI-assisted (Claude) first-pass mapping, with a separate human corrections file
- `dedupe.py`, which writes one consolidated request per owner and keeps every source request ID traceable

Merged asks that need different forms of evidence (for example a config and a sample) are marked `check_scope`.

## How to run

Requires Python 3.9 or later. No packages.

```
python3 dedupe.py
```

Review `output/review_sheet.csv` (low confidence first), add changes to `data/corrections.csv`, then run it again.

## Production changes

- Track the audit period, population and sample on each request, not only the type of evidence
- Collect configuration evidence through APIs, with a timestamp and source for each artifact
- Require a named reviewer and date on every mapping and correction
- Confirm with each auditor that reused evidence meets their testing needs
- Add automated tests and a CI check for unmapped or unknown IDs

## What the build showed

- Requests that sound alike can need different evidence: encryption at rest is not proof of integrity
- A customer contract is one source of legal requirements, not the full register
- One shared item can still need several forms of proof (a policy, a config, a sample), so those asks are flagged for a scope check
