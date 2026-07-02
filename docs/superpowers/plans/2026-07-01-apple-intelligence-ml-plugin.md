# Apple Intelligence ML Plugin Implementation Plan

> **Type:** Implementation plan  
> **For:** Agentic Codex workers maintaining this plugin repository  
> **Answers:** How to turn the scaffold into a public-safe Apple Intelligence and ML Codex plugin  
> **Not covered:** Raw Apple DocC storage, copied WWDC transcripts, Apple assets, or affiliation claims  
> **Prerequisites:** Network access for public source refreshes and local access to the WWDC corpus path named below  
> **Canonical sources:** `scripts/apple_doc_pipeline.py`, `sources/apple-doc-seeds.json`, `sources/wwdc-sources.json`, `sources/skill-playbooks/`

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the repository root as an installable Codex plugin named `apple-intelligence-ml` with public-safe Apple Intelligence and ML skills, source indexes, generated references, artwork, and validation.

**Architecture:** Keep source acquisition deterministic and rebuildable through `scripts/apple_doc_pipeline.py`. Commit only seed files, normalized indexes, distilled references, validation reports, and generated images; keep raw DocC and raw transcript/source caches ignored. Skills stay compact and load detailed, original guidance from their own `references/` folders.

**Tech Stack:** Codex plugin manifest JSON, Codex skills, YAML metadata, Python 3 standard library scripts, Apple DocC JSON endpoints, Python Apple FM SDK Sphinx pages, local WWDC markdown corpus, and JSON/YAML validation tests.

---

## File Structure

- Create `.codex-plugin/plugin.json` for plugin identity and Codex UI metadata.
- Create `agents/openai.yaml` for root UI metadata.
- Create `.gitignore`, `README.md`, `AGENTS.md`, `LICENSE`, and `pyproject.toml`.
- Create `sources/apple-doc-seeds.json` and `sources/wwdc-sources.json`.
- Create `scripts/apple_doc_pipeline.py` with `discover`, `crawl`, `normalize`, `generate`, `validate`, and `all` commands.
- Create `tests/test_plugin_contract.py` for manifest, skill, source, generated artifact, and public-content validation.
- Create `skills/<slug>/SKILL.md`, `skills/<slug>/agents/openai.yaml`, and `skills/<slug>/references/index.md` for each requested skill.
- Create shared `references/wwdc-index.md`.
- Generate `generated/apple-doc-crawl-manifest.json`, `generated/apple-ai-ml-topic-index.jsonl`, `generated/freshness-diff.md`, `generated/coverage-report.md`, `generated/dedupe-report.json`, and `generated/summary-copyright-audit.json`.
- Create project artwork under `assets/`, including `assets/logo.png`, `assets/plugin-card.png`, and `assets/skills/<slug>.png`.

### Task 1: Contract Tests And Seed Data

**Files:**
- Create: `tests/test_plugin_contract.py`
- Create: `sources/apple-doc-seeds.json`
- Create: `sources/wwdc-sources.json`
- Create: `.gitignore`
- Create: `pyproject.toml`

- [ ] **Step 1: Write failing validation tests**

```python
def test_plugin_manifest_contract(repo_root):
    manifest = json.loads((repo_root / ".codex-plugin" / "plugin.json").read_text())
    assert manifest["name"] == "apple-intelligence-ml"
    assert manifest["skills"] == "./skills/"

def test_all_required_skills_exist(repo_root):
    for slug in REQUIRED_SKILLS:
        assert (repo_root / "skills" / slug / "SKILL.md").exists()
        assert (repo_root / "skills" / slug / "agents" / "openai.yaml").exists()
        assert (repo_root / "skills" / slug / "references" / "index.md").exists()

def test_generated_artifacts_are_public_safe(repo_root):
    audit = json.loads((repo_root / "generated" / "summary-copyright-audit.json").read_text())
    assert audit["status"] == "pass"
    assert audit["raw_apple_docs_committed"] is False
    assert audit["apple_images_committed"] is False
```

- [ ] **Step 2: Run tests to verify red**

Run: `python3 -m pytest tests/test_plugin_contract.py -q`
Expected: FAIL because plugin files do not exist yet.

- [ ] **Step 3: Add seeds and ignore rules**

Create Apple seed JSON with reviewed roots for Core ML, Foundation Models, Visual Intelligence, Core AI, Python Apple FM SDK, App Intents, Evaluations, AppIntentsTesting, MusicUnderstanding, Vision image understanding, Core Spotlight LLM search, Image Playground, Core AI Torch/Optimization, and linked sample repos. Create WWDC source JSON from the local corpus path in `$APPLE_WWDC_CORPUS`, defaulting to `~/Downloads/Foundation Models and CoreML`. Ignore `.cache/`, `raw/`, `.docc-cache/`, `.wwdc-cache/`, and generated local temp files.

- [ ] **Step 4: Run tests again**

Run: `python3 -m pytest tests/test_plugin_contract.py -q`
Expected: still FAIL until plugin files and generated artifacts are added.

### Task 2: Plugin Scaffold And Skill Skeletons

**Files:**
- Create: `.codex-plugin/plugin.json`
- Create: `agents/openai.yaml`
- Create: `skills/*/SKILL.md`
- Create: `skills/*/agents/openai.yaml`
- Create: `skills/*/references/index.md`
- Create: `README.md`, `AGENTS.md`, `LICENSE`

- [ ] **Step 1: Implement plugin manifest**

Use strict semver, MIT license, `skills: "./skills/"`, non-Apple branding, `interface.defaultPrompt` with at most three prompts, and local asset paths under `./assets/`.

- [ ] **Step 2: Implement compact skills**

Each `SKILL.md` must use frontmatter with only `name` and `description`, then concise imperative workflow guidance that tells Codex which local references to read and how to avoid raw Apple content. Each `agents/openai.yaml` must include quoted strings and a `default_prompt` mentioning `$skill-name`.

- [ ] **Step 3: Run validation tests**

Run: `python3 -m pytest tests/test_plugin_contract.py -q`
Expected: failures only for pipeline/generated artifacts and images until later tasks complete.

### Task 3: Apple Doc Pipeline

**Files:**
- Create: `scripts/apple_doc_pipeline.py`
- Create: `generated/*.json`, `generated/*.jsonl`, `generated/*.md`
- Modify: `skills/*/references/index.md`
- Modify: `references/wwdc-index.md`

- [ ] **Step 1: Write failing tests for pipeline outputs**

Tests must assert each generated topic row has `canonical_id`, `title`, `source_url`, `skill`, `semantic_hash`, `summary`, and no copied raw DocC prose blocks.

- [ ] **Step 2: Implement pipeline**

`discover` resolves DocC JSON endpoints and Sphinx pages. `crawl` fetches into ignored cache only. `normalize` emits hashed topic records and API signature summaries. `generate` writes the committed indexes and skill references. `validate` checks coverage, duplicates, hashes, and copyright-safety.

- [ ] **Step 3: Run pipeline**

Run: `python3 scripts/apple_doc_pipeline.py all`
Expected: generated files exist, raw caches remain ignored, and coverage report has no unassigned in-scope topics.

- [ ] **Step 4: Run tests**

Run: `python3 -m pytest tests/test_plugin_contract.py -q`
Expected: failures only for missing bitmap assets until image task completes.

### Task 4: Original Bitmap Assets

**Files:**
- Create: `assets/logo.png`
- Create: `assets/plugin-card.png`
- Create: `assets/skills/*.png`

- [ ] **Step 1: Generate assets with built-in `image_gen`**

Generate a non-Apple abstract technical identity: neural mesh, silicon lattice, document cards, and developer-tool mood. Avoid Apple logo, SF Symbols, product UI, proprietary imagery, or text that implies affiliation.

- [ ] **Step 2: Place assets in workspace**

Copy final selected images into `assets/` and confirm plugin and skill metadata paths point at real files.

- [ ] **Step 3: Run tests**

Run: `python3 -m pytest tests/test_plugin_contract.py -q`
Expected: PASS.

### Task 5: Final Validation

**Files:**
- Modify as needed: all generated reports and docs

- [ ] **Step 1: Run plugin validation**

Run: `python3 "$CODEX_HOME/skills/.system/plugin-creator/scripts/validate_plugin.py" .`
Expected: PASS.

- [ ] **Step 2: Run skill validation**

Run: `for d in skills/*; do python3 "$CODEX_HOME/skills/.system/skill-creator/scripts/quick_validate.py" "$d"; done`
Expected: PASS for every skill.

- [ ] **Step 3: Run full tests**

Run: `python3 -m pytest -q`
Expected: PASS.

- [ ] **Step 4: Inspect git status**

Run: `git status --short`
Expected: only intentional plugin, source, generated, asset, test, and documentation files are listed.
