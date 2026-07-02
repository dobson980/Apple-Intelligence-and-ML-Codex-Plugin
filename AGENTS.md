# Repository Guidance

- Keep this plugin public-repo-safe: do not commit raw Apple DocC JSON, raw WWDC transcripts, Apple images, copied Apple sample code blocks, secrets, or proprietary branding.
- Prefer `scripts/apple_doc_pipeline.py all` for refreshes so generated indexes, skill references, WWDC mappings, and reports stay consistent.
- Keep each `SKILL.md` compact. Put detailed source-backed guidance in `skills/<slug>/references/index.md`.
- Preserve exact source URLs, semantic hashes, availability notes, and source family metadata in generated files.
- This plugin is not affiliated with Apple; retain that notice in user-facing docs and metadata.
