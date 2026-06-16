# Art Proposal Kit

Art Proposal Kit 是一套面向新媒體藝術創作計劃案的 CLI-assisted Markdown Harness。v2 使用 `art-proposal` CLI 建立工作區、檢查文件完整性與列出 command index；實際的創作整理、spec、plan、review 與 package 仍由使用者和 AI Agent 依 Markdown command 文件完成。

核心原則是：CLI 只做 scaffolding、check、navigation，不生成藝術內容、不呼叫 LLM、不取代 gate review。

## One-time Usage

Art Proposal Kit 的一般使用入口是 `uvx`。先建立並進入一個 proposal workspace，再執行一次性初始化：

```text
mkdir my-art-proposal
cd my-art-proposal
uvx --from git+https://github.com/<owner>/Art_Proposal_Kit.git@v0.0.1 art-proposal init --adapter codex
```

如果還沒有 release tag，可使用目前 Git 分支版本：

```text
uvx --from git+https://github.com/<owner>/Art_Proposal_Kit.git art-proposal init --adapter codex
```

因為 Python package 名稱是 `art-proposal-kit`，CLI command 名稱是 `art-proposal`，所以從 GitHub 執行時必須使用 `uvx --from ... art-proposal ...`。

## Quick Start

1. 建立並進入一個 proposal workspace。這個資料夾只對應一個 proposal。
2. 使用 uvx 初始化：

```text
uvx --from git+https://github.com/<owner>/Art_Proposal_Kit.git@v0.0.1 art-proposal init --adapter codex
```

3. 檢查狀態：

```text
uvx --from git+https://github.com/<owner>/Art_Proposal_Kit.git@v0.0.1 art-proposal check
```

4. 請 AI Agent 依提示讀取：

```text
.art-proposal/constitution.md
.art-proposal/workflow.md
.art-proposal/context-budget.md
.art-proposal/commands/art.intake.md
```

5. 從 `art.intake` 開始建立或更新：

```text
dossier.md
brief.md
```

6. 依序執行 ingestion、clarification、spec、plan、review。
7. 只有在 `review.md` 判定可 package 時，才執行 `art.package` 產出 `proposal.md`。

## Local Development

開發本 repo 時可使用 editable install：

```text
python -m pip install -e .
```

或直接用本地來源測試 uvx：

```text
uvx --from . art-proposal version
```

安裝後會提供：

```text
art-proposal
```

## Workspace Layout

```text
my-proposal-workspace/
  .art-proposal/
    kit.json
    constitution.md
    workflow.md
    context-budget.md
    commands/
      art.init.md
      art.check.md
      art.intake.md
      art.ingest.md
      art.clarify.md
      art.spec.md
      art.plan.md
      art.review.md
      art.package.md
      index.md
    templates/
    agents/
    rubrics/
    adapters/
  dossier.md
  brief.md
  submission-brief.md
  research.md
  art-spec.md
  technical-plan.md
  production-plan.md
  review.md
  proposal.md
```

不要在 workspace 內建立 `proposals/001-*` 或 `proposal/` 子資料夾保存主要產物。每個資料夾就是一個 proposal workspace。

## CLI

```text
art-proposal init [--adapter codex|claude-code] [--force]
art-proposal check [--json]
art-proposal commands [--json]
art-proposal version
```

### `init`

`art-proposal init` 永遠初始化目前資料夾。它會：

- 安裝 `.art-proposal/`。
- 建立缺失的 `dossier.md` 與 `brief.md`。
- 不建立 `proposal/` 或 `proposals/`。
- 預設不覆寫任何既有檔案。
- `--force` 只重新安裝 `.art-proposal/`，不覆寫 proposal 產物。

### `check`

`art-proposal check` 檢查：

- `.art-proposal/` 是否完整。
- `dossier.md`、`brief.md` 是否存在。
- 下一個建議 command。
- `review.md` 或 `proposal.md` 是否比主要來源舊。

`--json` 可輸出給 CI 或 agent 使用的結構化結果。

### `commands`

`art-proposal commands` 顯示 `art.*` command index，包含對應文件、用途、主要輸出與下一步提示。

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

`dossier.md` 是每個 proposal workspace 的動態上下文資料層。它保存使用者逐步確認的風格、理論、案例、技術、限制、文件來源與決策歷程。

正式 proposal 不應直接從一次對話生成，而應先經過 dossier、art spec、technical plan、production plan 與 review。

### Capability Envelope

正式主方案必須落在使用者或團隊可承受的能力邊界內。超出能力、預算、場地、時程或維護條件的內容，只能放在延伸可能、合作需求、外包項目或待驗證研究中。

### Grounded Mode and Exploratory Mode

`Grounded Mode` 用於正式計劃書、補助申請、展覽提案與技術計畫。它只能使用已確認材料、已批准候選項與有來源的資料。

`Exploratory Mode` 用於發散、靈感與比較方向。它可以提出新理論、新藝術家、新媒介或新技術，但不得直接進入正式 proposal。

## Workflow

| Stage | Command | Output |
| --- | --- | --- |
| Init | `art-proposal init` | `.art-proposal/`, `dossier.md`, `brief.md` |
| Check | `art-proposal check` | status, next command |
| Intake | `commands/art.intake.md` | `dossier.md`, `brief.md` |
| Ingestion | `commands/art.ingest.md` | updated `dossier.md`, `research.md`, `submission-brief.md` |
| Clarification | `commands/art.clarify.md` | updated `dossier.md`, questions |
| Art Spec | `commands/art.spec.md` | `art-spec.md`, updated research needs |
| Plan | `commands/art.plan.md` | `technical-plan.md`, `production-plan.md` |
| Review | `commands/art.review.md` | `review.md` |
| Package | `commands/art.package.md` | `proposal.md` |

## Quality Gates

Art Proposal Kit 提供四個品質門檻：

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

目前優先支援：

- Codex：`.art-proposal/adapters/codex.md`
- Claude Code：`.art-proposal/adapters/claude-code.md`

Adapter 只描述如何讓不同 AI Agent 使用這套文件；它們不要求額外 runtime、slash command 或服務。

## Non-goals

Art Proposal Kit v2 不做：

- LLM provider integration。
- agent runtime、多代理編排框架或 LLM bridge。
- 資料庫、Web UI、CMS 或 RAG 系統。
- 多 proposal workspace 管理。
- ComfyUI、TouchDesigner、Ableton、硬體或其他創作工具串接。
- 自動替使用者決定創作方向。
- 把未確認理論、藝術家案例或高風險技術寫入正式主方案。

## Implementation Status

目前提供 v2 Python + Typer CLI-assisted Markdown Harness。CLI 的職責是初始化、檢查與導引；正式 proposal 仍必須由 grounded workflow 與 quality gates 控制。
