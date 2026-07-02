# Apple Doc Refresh Reference

This reference is generated from public metadata, source links, hashes, and original summaries. It intentionally omits raw Apple prose, raw DocC JSON, Apple images, and large sample-code blocks.

## Source Families

- No generated source families are assigned yet; run `$apple-doc-refresh`.

## Refresh Source Surfaces

- `sources/apple-doc-seeds.json` owns public source roots, endpoints, skill ownership, and tags.
- `sources/wwdc-sources.json` owns public-safe WWDC file and session indexing.
- `sources/skill-playbooks/` owns generated workflow, verification, and anti-pattern guidance.
- `schemas/` owns source, topic, coverage, WWDC, and skill manifest contracts.
- `generated/source-graph.json`, `generated/apple-ai-ml-topic-index.jsonl`, `generated/apple-ai-ml-availability.jsonl`, `generated/wwdc-extraction-index.jsonl`, `generated/extraction-coverage.json`, and `generated/source-quality-report.md` are the refresh outputs to inspect.
- This skill is process-backed rather than assigned to one Apple API root; use the repo-local surfaces above as its source evidence.

## Implementation Playbook

### Treat seeds as the reviewed source boundary

Use seed files to decide what the public pipeline may fetch and summarize. Do not let raw cache contents, local transcript files, or exploratory downloads become committed source material.

### Use semantic hashes as review signals

Changed hashes are not failures by themselves. They are prompts to compare source URL, title, availability, signatures, tags, and generated summary so reviewers know whether behavior changed.

### Let freshness diffs define review scope

Start review with new topics, removed topics, changed hashes, and unassigned candidates, then follow only the affected source families into skill references and reports.

### Keep public metadata separate from raw sources

Commit normalized indexes, links, hashes, compact original summaries, availability notes, and reports. Keep raw DocC JSON, raw transcript text, Apple images, and copied samples out of the repository.

### Validate immediately after every rebuild

Run JSON validation and the plugin contract tests before editing prose. Validation catches schema drift, missing generated sections, malformed playbooks, and public-safety regressions early.

### Tie release notes to source families

Describe refreshes by changed source families, topic counts, hash review, validation commands, and public-safety audit status rather than copying Apple announcement text or generated summaries.

## Workflow

1. Capture the current git status and identify parallel-worker edits before changing seeds or playbooks, then avoid touching unrelated scripts, tests, generated files, or skills.
2. Review seed additions or edits first: use public URLs, assign owning and secondary skills deliberately, add concrete tags, and remove candidates that cannot be public-repo-safe.
3. Run the exact rebuild command from the repo root: python3 scripts/apple_doc_pipeline.py all, so indexes, skill references, WWDC mappings, assets, and reports stay consistent.
4. Inspect the generated freshness diff for new topics, removed topics, changed semantic hashes, unassigned candidates, and availability notes that require human review.
5. Review crawl manifest, coverage report, dedupe report, topic index samples, and copyright audit output before trusting generated skill or reference changes.
6. Validate JSON and tests, including python3 -m json.tool on changed playbooks and python3 -m pytest tests/test_plugin_contract.py when the full pipeline was rebuilt.
7. Audit the final diff for public-repo safety: no raw DocC JSON, raw WWDC transcript text, Apple images, large sample code blocks, secrets, or proprietary branding.
8. Prepare a release checklist that names source families changed, semantic-hash changes reviewed, validation commands run, generated reports checked, and known gaps.

## Verification Matrix

- Run python3 scripts/apple_doc_pipeline.py all from the repository root and confirm the command exits successfully before reviewing generated output.
- Run python3 -m json.tool on every changed source JSON file, including each playbook, seed file, or WWDC manifest touched by the refresh.
- Run python3 -m pytest tests/test_plugin_contract.py after a rebuild to verify required skills, playbooks, generated references, metadata, and reports still satisfy the contract.
- Open generated summary-copyright-audit output and confirm the status passes with raw Apple docs, raw WWDC transcripts, Apple images, and large copied sample blocks marked absent.
- Review generated freshness diff and semantic-hash changes against source URL, title, availability, tags, and API signature changes before calling the refresh complete.
- Search the final diff for raw DocC payloads, transcript-like paragraphs, Apple image assets, secrets, copied sample blocks, and affiliation claims.

## Anti-Patterns

- Manually editing generated skills, references, indexes, reports, or assets instead of fixing seeds, playbooks, or the pipeline input that produces them.
- Committing raw Apple DocC JSON, raw WWDC transcripts, Apple images, large Apple sample code blocks, local caches, or secrets.
- Ignoring freshness-diff entries or changed semantic hashes because tests passed, leaving API shape or availability changes unreviewed.
- Adding broad source seeds without owning skills, tags, public URLs, or a plan for dedupe, copyright audit, coverage, and release review.
- Claiming refreshed guidance is current without recording the rebuild command, validation commands, generated report checks, and remaining evidence gaps.

## Source Reading Checklist

- scripts/apple_doc_pipeline.py all workflow and stage outputs for discover, crawl, normalize, generate, report, and validation behavior.
- sources/apple-doc-seeds.json and sources/wwdc-sources.json for source roots, source families, topic ownership, tags, session metadata, and public-safe inputs.
- Generated freshness diff, crawl manifest, coverage report, dedupe report, topic index, semantic hashes, and copyright audit reports after each rebuild.
- Skill playbook JSON schema and public-repo-safe policy for list sizes, entry length, generated skill sections, source family metadata, and prohibited raw assets.
- Repository guidance for avoiding raw DocC JSON, raw WWDC transcripts, Apple images, copied Apple sample code, secrets, and affiliation claims.

## Source Topics

- No generated source topics are assigned yet; run `$apple-doc-refresh`.

## WWDC Corpus Notes

- No local WWDC sessions are assigned to this skill.

## Public-Safe Use

- Cite links and generated hashes when provenance matters.
- Re-check live documentation for beta or OS-specific API names before committing production code.
- Keep examples short and original; refer to Apple samples by link instead of copying them.
