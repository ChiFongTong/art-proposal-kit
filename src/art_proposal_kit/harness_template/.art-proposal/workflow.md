# Art Proposal Kit Workflow

本流程必須搭配 `constitution.md` 與 `context-budget.md` 使用。所有 agent 在執行任何 command 前，應先讀取 `constitution.md`、本文件、目前 command，以及根目錄的 `dossier.md`。

## 建議目錄

```text
my-proposal-workspace/
  .art-proposal/
    kit.json
    constitution.md
    workflow.md
    context-budget.md
    commands/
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

每個 workspace 只代表一個 proposal。不要在同一個 workspace 內建立 `proposals/` 或 `proposal/` 子資料夾來保存主要產物。

## 標準流程

| 階段 | Command | 主要角色 | 主要輸出 | Gate |
| --- | --- | --- | --- | --- |
| Init | `commands/art.init.md` | 使用者, CLI | `.art-proposal/`, `dossier.md`, `brief.md` | 無 |
| Check | `commands/art.check.md` | 使用者, CLI | workspace status, next command | 無 |
| Intake | `commands/art.intake.md` | Context Curator, Creative Director | `dossier.md`, `brief.md` | 無 |
| Ingestion | `commands/art.ingest.md` | Context Curator | 更新 `dossier.md`, `research.md`, `submission-brief.md` | Grounding Gate |
| Clarification | `commands/art.clarify.md` | Context Curator, Creative Director | 釐清問題與更新 dossier | 無 |
| Art Spec | `commands/art.spec.md` | Creative Director | `art-spec.md`, updated research needs | Grounding Gate |
| Technical and Production Plan | `commands/art.plan.md` | Technical Producer | `technical-plan.md`, `production-plan.md` | Capability Gate |
| Review | `commands/art.review.md` | Gate Reviewer | `review.md` | Grounding, Capability, Proposal, Submission |
| Package | `commands/art.package.md` | Proposal Editor | `proposal.md` | 必須已通過 review |

## 文件優先順序

1. `.art-proposal/constitution.md`
2. 徵件簡章、補助規則、使用者文件與使用者明確輸入
3. `dossier.md`
4. `submission-brief.md`
5. 其他根目錄提案文件
6. AI Agent 的一般知識與建議

## Gate 狀態

- `pass`：可進入下一階段。
- `revise`：可繼續工作，但正式 proposal 前必須修正。
- `block`：不得進入下一階段，必須回到指定文件修正。

## 最小操作流程

1. 在要撰寫 proposal 的資料夾中執行 `art-proposal init`。
2. 執行 `art-proposal check` 確認 workspace 狀態。
3. 請 AI Agent 讀取 `.art-proposal/constitution.md`、`.art-proposal/workflow.md`、`.art-proposal/context-budget.md`。
4. 執行 `commands/art.intake.md`，建立或更新 `dossier.md` 與 `brief.md`。
5. 逐步執行 ingestion、clarification、spec、plan、review。
6. 只有在 `review.md` 判定可 package 時，才執行 `commands/art.package.md` 產出正式 `proposal.md`。
