# Art Proposal Kit

Art Proposal Kit 是一套面向新媒體藝術創作計劃案的輕量規格驅動 Harness。v1 採用 **One-time Usage only**：不提供 CLI、不提供初始化工具、不啟動 runtime，也不依賴任何特定 AI 供應商。

它的核心是一組可直接複製到創作專案中的 Markdown 規格文件，讓 Codex、Claude Code 或其他 AI Agent 能在明確約束下，協助使用者從初步創作發想到可實作、可提交的計劃書。

## What Is Included

```text
.art-proposal/
  constitution.md
  workflow.md
  templates/
    dossier.md
    brief.md
    art-spec.md
    research.md
    technical-plan.md
    production-plan.md
    proposal.md
    review.md
    submission-brief.md
  commands/
    art.intake.md
    art.ingest.md
    art.clarify.md
    art.spec.md
    art.plan.md
    art.review.md
    art.package.md
  agents/
    context-curator.md
    creative-director.md
    technical-producer.md
    proposal-editor.md
    gate-reviewer.md
  rubrics/
    grounding-gate.md
    capability-gate.md
    proposal-gate.md
    submission-gate.md
  adapters/
    codex.md
    claude-code.md
```

`.art-proposal/constitution.md` 是最高優先級規範。所有 agent、command、template 與 rubric 都必須遵守它。

## Minimal Usage

1. 將 `.art-proposal/` 複製到你的創作專案或提案工作資料夾。
2. 在該專案建立提案目錄，例如：

```text
proposals/
  001-project-name/
```

3. 請 AI Agent 先讀取：

```text
.art-proposal/constitution.md
.art-proposal/workflow.md
```

4. 從 `commands/art.intake.md` 開始，建立：

```text
proposals/001-project-name/dossier.md
proposals/001-project-name/brief.md
```

5. 依序執行 ingestion、clarification、spec、plan、review。
6. 只有在 `review.md` 判定可 package 時，才執行 `commands/art.package.md` 產出正式 `proposal.md`。

## Suggested Project Layout

```text
my-art-project/
  .art-proposal/
  proposals/
    001-project-name/
      dossier.md
      submission-brief.md
      brief.md
      art-spec.md
      research.md
      technical-plan.md
      production-plan.md
      review.md
      proposal.md
```

`proposals/` 不屬於 Harness 本體；它是每個創作專案自己的提案輸出區。

## Core Method

Art Proposal Kit 的第一原則不是讓 AI 更會自由發想，而是讓 AI 更能被約束、追溯與審查。

### Progressive Grounding

所有重要資訊都必須標示狀態：

- `confirmed`：使用者明確確認，可進入正式文件。
- `candidate`：可能有用，但尚未獲得使用者批准。
- `inferred`：AI 從對話或文件推測，必須標示來源與不確定性。
- `unknown`：目前缺資料，需要釐清或保守處理。
- `rejected`：使用者已排除，後續不得再引入主方案。

### Living Dossier

`dossier.md` 是每個提案的動態上下文資料層。它保存使用者逐步確認的風格、理論、案例、技術、限制、文件來源與決策歷程。

正式 proposal 不應直接從一次對話生成，而應先經過 dossier、art spec、technical plan、production plan 與 review。

### Capability Envelope

正式主方案必須落在使用者或團隊可承受的能力邊界內。超出能力、預算、場地、時程或維護條件的內容，只能放在延伸可能、合作需求、外包項目或待驗證研究中。

### Grounded Mode and Exploratory Mode

`Grounded Mode` 用於正式計劃書、補助申請、展覽提案與技術計畫。它只能使用已確認材料、已批准候選項與有來源的資料。

`Exploratory Mode` 用於發散、靈感與比較方向。它可以提出新理論、新藝術家、新媒介或新技術，但不得直接進入正式 proposal。

## Workflow

| Stage | Command | Output |
| --- | --- | --- |
| Intake | `commands/art.intake.md` | `dossier.md`, `brief.md` |
| Ingestion | `commands/art.ingest.md` | updated `dossier.md`, `research.md`, `submission-brief.md` |
| Clarification | `commands/art.clarify.md` | updated `dossier.md`, questions |
| Art Spec | `commands/art.spec.md` | `art-spec.md`, updated research needs |
| Plan | `commands/art.plan.md` | `technical-plan.md`, `production-plan.md` |
| Review | `commands/art.review.md` | `review.md` |
| Package | `commands/art.package.md` | `proposal.md` |

## Quality Gates

Art Proposal Kit v1 提供四個品質門檻：

- `grounding-gate.md`：檢查核心主張是否有來源，AI 建議是否被正確標示。
- `capability-gate.md`：檢查技術與製作是否落在 Capability Envelope 內。
- `proposal-gate.md`：檢查提案是否清楚、可信、可審查。
- `submission-gate.md`：檢查是否符合徵件簡章、補助規則或提交格式。

所有 gate 使用統一格式：

```yaml
gate:
status: pass | revise | block
issues:
required_actions:
can_proceed:
```

若任一 gate 回傳 `block`，不得繼續產出正式 proposal，必須先回到對應階段修正。

## Adapter Guidance

目前 v1 優先支援：

- Codex：見 `.art-proposal/adapters/codex.md`
- Claude Code：見 `.art-proposal/adapters/claude-code.md`

Adapter 只描述如何讓不同 AI Agent 使用這套文件；它們不要求額外工具、套件、slash command 或服務。

## Non-goals

Art Proposal Kit v1 明確不做：

- CLI、初始化器、同步器或升級器。
- package metadata、依賴管理、資料庫或 Web UI。
- agent runtime、多代理編排框架或 LLM bridge。
- ComfyUI、TouchDesigner、Ableton、硬體或其他創作工具串接。
- 自動替使用者決定創作方向。
- 把未確認理論、藝術家案例或高風險技術寫入正式主方案。

## Implementation Status

目前已提供 v1 One-time Usage 文件 Harness。下一步若要延伸，應優先在不破壞可複製性的前提下補強模板、rubric 與 adapter，而不是先建立 runtime。
