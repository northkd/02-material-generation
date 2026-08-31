# Bilingual Disordered-Material Research Prompt Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the Cycle Double Cover proof prompt in `cdc_prompt.md` with a bilingual Chinese-English prompt that orchestrates a rigorous multi-agent search for a paper-level conditional generative algorithm for Li/Na/K-containing disordered inorganic materials.

**Architecture:** The rewritten Markdown file will pair Chinese and English requirements section by section. It will define capabilities and audit criteria without fixing the eventual algorithm pipeline, and it will preserve the original prompt's dynamic portfolio search, approach registry, blocking, adversarial review, and persistence mechanisms. Literature review will include two fresh-session Antigravity CLI audits with Gemini 3.7 Flash High, followed by primary-source verification by the root agent.

**Tech Stack:** Markdown, shell-based structural checks with `rg`, Antigravity CLI 1.1.22 (`agy`), Gemini model `gemini-3.7-flash-high`.

## Global Constraints

- Normative source: `docs/superpowers/specs/2026-08-30-disordered-material-generation-prompt-design.md`.
- Modify only `cdc_prompt.md`; do not alter the local paper corpus or the approved specification.
- Present Chinese first and equivalent English second within every numbered topic.
- Either language must remain complete enough to use independently.
- Scope includes disordered inorganic materials containing Li, Na, or K; it is not restricted to solid electrolytes.
- Ionic conductivity is not a required condition, label, oracle, or optimization target.
- Do not prescribe diffusion, flow matching, a two-stage architecture, or a fixed disorder boundary as the only valid answer.
- Treat average-disorder-to-explicit-configuration generation as an important candidate problem, not a mandatory pipeline.
- Do not require universal interatomic potentials, property fine-tuning, code implementation, or fabricated experimental results.
- Use `gemini-3.7-flash-high` through `agy` for independent literature discovery and novelty challenge; do not use `--dangerously-skip-permissions`.
- This workspace is not a Git repository. Do not initialize one and do not include commit commands during execution.

---

### Task 1: Replace the Mathematical-Proof Task With the Bilingual Research Contract

**Files:**
- Modify: `cdc_prompt.md:1`

**Interfaces:**
- Consumes: approved scope and completion criteria in specification Sections 1–4.
- Produces: bilingual title, usage note, task statement, complete-solution contract, scientific scope, and condition semantics used by later prompt sections.

- [ ] **Step 1: Confirm the source file still contains the original CDC prompt**

Run:

```bash
sed -n '1,80p' cdc_prompt.md
```

Expected: the title contains `A PROOF OF THE CYCLE DOUBLE COVER CONJECTURE`, and the file is approximately 50 lines long. Stop if it has already been independently rewritten.

- [ ] **Step 2: Replace the old title, abstract, graph definitions, proof target, and theorem-specific exclusions**

Use `apply_patch` to replace the complete existing file with a bilingual skeleton beginning exactly with these headings:

```markdown
# 含 Li/Na/K 无序无机材料条件生成算法研究 Prompt
# Research Prompt for Conditional Generative Algorithms for Li/Na/K-Containing Disordered Inorganic Materials

## 使用说明 / Usage Note
## 1. 当前任务陈述 / Current Task Statement
## 2. 什么才算完整方案 / What Counts as a Complete Solution
## 3. 科学范围与条件接口 / Scientific Scope and Condition Interface
## 4. 条件语义与数据构建 / Condition Semantics and Dataset Construction
```

Under every heading, add `### 中文` followed by `### English`. Include all of the following exact requirements in both languages:

- design one novel paper-level conditional generative algorithm rather than implement code or report completed experiments;
- cover disordered inorganic materials containing at least one of Li, Na, or K without requiring a solid-electrolyte application;
- accept arbitrary subsets of chemical, compositional, bond-length, bond-angle, coordination, crystallographic, occupancy, vacancy, split-position, RDF, many-body, and SRO conditions;
- automatically extract deterministic condition labels from known structures whenever possible;
- define neighbors, bonds, coordination, partial-occupancy semantics, missing-condition masks, conflict handling, and independent condition verification;
- leave the model family, disorder representation, cell representation, supported disorder scope, and one-stage/two-stage decision open;
- require a complete mathematical representation, symmetry treatment, condition encoding, generation process, losses, inference, data, baselines, metrics, ablations, complexity, limitations, and falsifiable hypotheses;
- reject vague answers such as “use diffusion,” “add conditioning to DMFlow,” or “filter generated samples.”

- [ ] **Step 3: Check that theorem-specific language has been removed from the new core contract**

Run:

```bash
rg -n -i 'cycle double cover|bridgeless|multigraph|complete affirmative proof|eight hours|8 hours' cdc_prompt.md
```

Expected: no matches.

- [ ] **Step 4: Check that both languages contain the central scope and non-goals**

Run:

```bash
rg -n 'Li/Na/K|Li、Na|solid electrolyte|固态电解质|ionic conductivity|离子电导率|two-stage|两级' cdc_prompt.md
```

Expected: matches in both Chinese and English stating that the domain contains Li/Na/K, is not restricted to solid electrolytes, does not require ionic conductivity, and does not mandate a two-stage pipeline.

### Task 2: Add Literature Review and Dynamic Multi-Agent Search Governance

**Files:**
- Modify: `cdc_prompt.md`

**Interfaces:**
- Consumes: bilingual research contract from Task 1 and specification Sections 5–8.
- Produces: operational literature review, approach registry, independence policy, blocking rules, reopening rules, and cross-pollination policy.

- [ ] **Step 1: Add the bilingual literature and novelty section**

Append this heading pair after Section 4:

```markdown
## 5. 文献与新颖性边界 / Literature and Novelty Boundary
```

In both languages, require primary-source comparison with at least CDVAE, DiffCSP, MatterGen, FlowMM, Dis-GEN, DMFlow, Dismai-Bench, SQS, and newer verified work. Require a point-by-point difference matrix over representation, condition semantics, generative mechanism, constraints, training objective, disorder scope, and evaluation. Explicitly separate prior authors' claims, verified facts, and the current proposal's inferences.

- [ ] **Step 2: Add the tested Antigravity CLI workflow**

Include this tested, directly runnable blind-review command in both language blocks:

```bash
agy --model gemini-3.7-flash-high --effort high --sandbox \
  --print-timeout 10m \
  --print='Act as an independent literature scout. Search for prior work on conditional generation of disordered inorganic materials, explicit disorder configurations, partial occupancies, local-environment conditioning, bond-length or bond-angle conditioning, coordination-motif conditioning, short-range-order generation, and Li/Na/K-containing materials. Do not assume a favored algorithm. Return exact titles, authors, years, venues, DOI or arXiv identifiers when available, the precise overlap with this research task, and a verification-needed flag for every item. Separate direct competitors from neighboring methods. Do not claim that an item is verified merely because it appears in search results.'
```

Require two fresh sessions without `--continue` or `--conversation`:

1. blind query expansion before the root agent communicates a favored route;
2. adversarial novelty review after a primary proposal exists.

For the second review, instruct the root agent to construct a fresh `--print` value that contains the complete primary proposal after a `PRIMARY PROPOSAL FOLLOWS:` delimiter and asks Gemini to make the strongest evidence-backed case that the proposal has precedent or is merely a combination of known modules. Do not reuse the blind-search conversation.

State that Gemini output is candidate discovery and criticism, not accepted bibliographic evidence. Require the root agent to verify final entries against paper text, official arXiv metadata, Crossref/DOI records, or publisher pages. Require unverified candidates to stay labeled and prohibit them from supporting novelty claims. If `agy` is unavailable, record the skipped audit and continue with other sources.

- [ ] **Step 3: Add dynamic search-governance sections**

Append these headings:

```markdown
## 6. 动态多代理方法搜索 / Dynamic Multi-Agent Search
## 7. 方法族登记、阻塞与重开 / Approach Registry, Blocking, and Reopening
```

In both languages, require early independent exploration of these families without presenting any one as mandatory:

- hierarchical average-to-explicit generation;
- direct large explicit-structure generation;
- local-motif or coordination-polyhedron assembly;
- space-group/Wyckoff/occupancy grammars;
- many-body-correlation, SRO, or statistical-field generation;
- diffusion, flow matching, Bayesian flow, autoregressive, and graph models;
- differentiable constraints, projection, correction, and constrained sampling;
- unified versus separate treatment of crystalline disorder, positional disorder, interfaces, and amorphous structures.

Require an explicit registry with these exact fields:

```text
representation | supported_disorder | conditions | invariances |
generation_process | training_objective | data | novelty |
unresolved_gap | evidence | status
```

Define statuses `active`, `promising`, `blocked`, `reopened`, and `rejected`. Block routes that assume average occupancies uniquely determine local configurations, omit neighbor definitions, destroy the target distribution during projection, require unavailable labels, use self-evaluation as the only verifier, make unsupported scalability claims, or merely combine known modules. Reopen only after a materially new representation, constraint, objective, dataset construction, or theoretical argument appears.

- [ ] **Step 4: Verify literature-review and registry requirements are present in both languages**

Run:

```bash
rg -n 'gemini-3\.7-flash-high|盲检索|blind query|新颖性对抗|adversarial novelty|representation.*supported_disorder|blocked|阻塞' cdc_prompt.md
```

Expected: the model command appears, both review stages appear in Chinese and English, the registry schema appears, and blocking terminology is defined.

### Task 3: Add Adversarial Audit, Evaluation, Final Deliverable, and Stopping Rules

**Files:**
- Modify: `cdc_prompt.md`

**Interfaces:**
- Consumes: approach registry and literature workflow from Task 2 and specification Sections 7, 9–13.
- Produces: audit gates, evaluation contract, output schema, scientific-integrity rules, and the final complete bilingual prompt.

- [ ] **Step 1: Add the adversarial audit section**

Append:

```markdown
## 8. 对抗审查 / Adversarial Audit
```

Require independent reviewers to return concrete counterexamples, failure constructions, equations, complexity analyses, or executable metric definitions. In both languages, cover condition incompatibility, neighbor-cutoff sensitivity, periodic/rotation/translation/permutation symmetry, average-explicit consistency, memorization and leakage, multimodality under the same macro condition, guidance collapse, novelty beyond prior work, scalability, and metrics that reward trivial or chemically implausible samples.

- [ ] **Step 2: Add evaluation, split, baseline, and ablation requirements**

Append:

```markdown
## 9. 评价、泛化、基线与消融 / Evaluation, Generalization, Baselines, and Ablations
```

In both languages, require deterministic external evaluation of element-set accuracy, composition error, bond-length and bond-angle distributions, RDF and many-body distributions, coordination or motif matching, occupancy/vacancy/stoichiometric conservation, SRO or structure-factor error, and average-explicit consistency. Also require validity, chemical plausibility, diversity, within-condition mode collapse, novelty, leakage, calibration, runtime, memory, and scaling with atom count.

Require random, held-out-composition, held-out-chemical-system, held-out-prototype, and held-out-condition-combination splits plus Li/Na/K transfer. Require ordered generators, average-disorder generators, traditional random/SQS/Monte Carlo methods, and the closest conditional generator as baselines. Require ablations over condition channels, average-local coupling, correlation constraints, symmetry, guidance/projection, and scalar-versus-distributional conditions.

- [ ] **Step 3: Add the required final output**

Append:

```markdown
## 10. 最终输出要求 / Required Final Output
```

Require one audited primary proposal and, when substantial risk remains, one mechanistically different fallback. Require these twelve deliverables in both languages:

1. one-page contribution summary;
2. problem and scope;
3. literature-difference matrix;
4. mathematical representation;
5. components and data flow;
6. losses and inference algorithms;
7. datasets and automatic condition extraction;
8. experiments, baselines, metrics, and ablations;
9. complexity and resource estimates;
10. risk registry and failure modes;
11. paper-ready contribution claims;
12. hypotheses still requiring experiments.

- [ ] **Step 4: Add persistence and scientific-integrity stopping rules**

Append:

```markdown
## 11. 停止规则与科研诚信 / Stopping Rule and Scientific Integrity
```

In both languages, require several genuinely distinct approach families, multiple search rounds when initial routes fail, and independent novelty, physical-consistency, and feasibility audits before returning. Prohibit fabricated results, dataset sizes, code status, and performance gains. Require every unverified statement to be labeled as a hypothesis or expectation. If no risk-free proposal exists, return the strongest complete proposal with exact risks and decisive experiments instead of fabricated certainty.

- [ ] **Step 5: Add an explicit non-goals footer**

Append:

```markdown
## 12. 非目标 / Non-Goals
```

Repeat in both languages that the prompt does not require implementation, ionic-conductivity optimization, conductivity labels, universal-potential use or fine-tuning, a fixed generative family, a mandatory two-stage pipeline, simultaneous coverage of every disorder class, or restriction to solid electrolytes.

### Task 4: Verify Bilingual Completeness and Independent Review

**Files:**
- Verify: `cdc_prompt.md`

**Interfaces:**
- Consumes: complete prompt from Tasks 1–3.
- Produces: evidence that the prompt is structurally complete, bilingual, free of stale theorem language, and independently reviewed.

- [ ] **Step 1: Verify all numbered topics and bilingual blocks**

Run:

```bash
rg -n '^## [0-9]+\.|^### 中文$|^### English$' cdc_prompt.md
```

Expected: Sections 1 through 12 appear in order, with one `### 中文` and one `### English` block per numbered section.

- [ ] **Step 2: Scan for placeholders and stale instructions**

Run:

```bash
rg -n -i 'T[O]DO|T[B]D|PLACE[H]OLDER|cycle double cover|bridgeless|multigraph|complete affirmative proof|eight hours|8 hours' cdc_prompt.md
```

Expected: no matches.

- [ ] **Step 3: Verify all major scope constraints**

Run:

```bash
rg -n 'Li/Na/K|Li、Na|键长|bond length|键角|bond angle|配位|coordination|部分占有|partial occup|任意子集|arbitrary subsets|不预先规定|will not prescribe' cdc_prompt.md
```

Expected: every major concept has both a Chinese and an English match.

- [ ] **Step 4: Run an independent Antigravity prompt audit**

Run:

```bash
agy --model gemini-3.7-flash-high --effort high --sandbox \
  --print-timeout 10m \
  --print='Read cdc_prompt.md only. Do not edit files. Audit whether its Chinese and English requirements are semantically aligned, whether it accidentally mandates a specific algorithm pipeline, whether the literature-review workflow treats model output as unverified leads rather than sources, and whether the final deliverable is sufficient for a paper-level algorithm design. Return PASS or FAIL, then list exact section-level issues.'
```

Expected: `PASS`, or a finite list of exact section-level issues. If issues are reported, verify each against the approved specification and patch only confirmed issues.

- [ ] **Step 5: Perform the final file review**

Run:

```bash
wc -l cdc_prompt.md
sed -n '1,520p' cdc_prompt.md
```

Expected: a coherent bilingual prompt with no truncated section, malformed code fence, or unmatched list; final length is expected to be substantially longer than the original 50-line prompt.

- [ ] **Step 6: Record the non-Git handoff**

Run:

```bash
git rev-parse --show-toplevel
```

Expected: failure stating that the directory is not a Git repository. Do not initialize a repository. Report the modified file and verification results directly to the user.
