---
name: apple-doc-refresh
description: "Apple doc refresh workflows for crawling, diffing, validating, and regenerating public-safe references as Apple Intelligence and ML documentation changes."
---

# Apple Doc Refresh

Use this skill to produce source-backed Apple Intelligence and ML implementation guidance. Keep all outputs public-repo-safe: cite source links, summarize in original words, and do not copy Apple prose, Apple images, raw DocC JSON, raw WWDC transcript text, or large sample-code blocks.
Read `references/index.md` before implementation for the detailed playbook, source topics, WWDC notes, verification matrix, and anti-patterns.

## When To Use

- Refresh generated Apple Intelligence and ML references after new SDKs, beta documentation, WWDC sessions, source roots, or public API availability changes.
- Add or review source seeds before regenerating skill references, topic indexes, freshness reports, coverage reports, and public-repo-safe skill guidance.
- Investigate freshness diffs, changed semantic hashes, removed topics, duplicate canonical identifiers, unassigned candidates, or stale generated skill content.
- Prepare a release of the plugin where generated outputs, source manifests, copyright audit reports, and skill playbooks must be validated together.

## Required Source Reading

- scripts/apple_doc_pipeline.py all workflow and stage outputs for discover, crawl, normalize, generate, report, and validation behavior.
- sources/apple-doc-seeds.json and sources/wwdc-sources.json for source roots, source families, topic ownership, tags, session metadata, and public-safe inputs.
- Generated freshness diff, crawl manifest, coverage report, dedupe report, topic index, semantic hashes, and copyright audit reports after each rebuild.
- Skill playbook JSON schema and public-repo-safe policy for list sizes, entry length, generated skill sections, source family metadata, and prohibited raw assets.

## Workflow

1. Capture the current git status and identify parallel-worker edits before changing seeds or playbooks, then avoid touching unrelated scripts, tests, generated files, or skills.
2. Review seed additions or edits first: use public URLs, assign owning and secondary skills deliberately, add concrete tags, and remove candidates that cannot be public-repo-safe.
3. Run the exact rebuild command from the repo root: python3 scripts/apple_doc_pipeline.py all, so indexes, skill references, WWDC mappings, assets, and reports stay consistent.
4. Inspect the generated freshness diff for new topics, removed topics, changed semantic hashes, unassigned candidates, and availability notes that require human review.
5. Review crawl manifest, coverage report, dedupe report, topic index samples, and copyright audit output before trusting generated skill or reference changes.
6. Validate JSON and tests, including python3 -m json.tool on changed playbooks and python3 -m pytest tests/test_plugin_contract.py when the full pipeline was rebuilt.
7. Audit the final diff for public-repo safety: no raw DocC JSON, raw WWDC transcript text, Apple images, large sample code blocks, secrets, or proprietary branding.

## Verification

- Run python3 scripts/apple_doc_pipeline.py all from the repository root and confirm the command exits successfully before reviewing generated output.
- Run python3 -m json.tool on every changed source JSON file, including each playbook, seed file, or WWDC manifest touched by the refresh.
- Run python3 -m pytest tests/test_plugin_contract.py after a rebuild to verify required skills, playbooks, generated references, metadata, and reports still satisfy the contract.
- Open generated summary-copyright-audit output and confirm the status passes with raw Apple docs, raw WWDC transcripts, Apple images, and large copied sample blocks marked absent.
- Review generated freshness diff and semantic-hash changes against source URL, title, availability, tags, and API signature changes before calling the refresh complete.

## Anti-Patterns

- Manually editing generated skills, references, indexes, reports, or assets instead of fixing seeds, playbooks, or the pipeline input that produces them.
- Committing raw Apple DocC JSON, raw WWDC transcripts, Apple images, large Apple sample code blocks, local caches, or secrets.
- Ignoring freshness-diff entries or changed semantic hashes because tests passed, leaving API shape or availability changes unreviewed.
- Adding broad source seeds without owning skills, tags, public URLs, or a plan for dedupe, copyright audit, coverage, and release review.
- Claiming refreshed guidance is current without recording the rebuild command, validation commands, generated report checks, and remaining evidence gaps.

## Public-Safe Boundaries

- Do not claim Apple affiliation or use Apple branding assets.
- Do not paste long excerpts from Apple documentation or WWDC transcripts.
- If documentation may have changed, run `$apple-doc-refresh` or ask to refresh before relying on stale generated references.
