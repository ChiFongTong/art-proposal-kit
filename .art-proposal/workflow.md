# Art Proposal Kit Workflow

本流程必須搭配 `constitution.md` 使用。所有 agent 在執行任何 command 前，應先讀取 `constitution.md`、本文件，以及目前提案目錄中的 `dossier.md`。

## 建議目錄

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

## 標準流程

| 階段 | Command | 主要角色 | 主要輸出 | Gate |
| --- | --- | --- | --- | --- |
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
3. `proposals/*/dossier.md`
4. `proposals/*/submission-brief.md`
5. 其他提案文件
6. AI Agent 的一般知識與建議

## Gate 狀態

- `pass`：可進入下一階段。
- `revise`：可繼續工作，但正式 proposal 前必須修正。
- `block`：不得進入下一階段，必須回到指定文件修正。

## 最小操作流程

1. 複製 `.art-proposal/` 到創作專案。
2. 建立 `proposals/001-project-name/`。
3. 請 AI Agent 讀取 `.art-proposal/constitution.md` 與 `.art-proposal/workflow.md`。
4. 執行 `commands/art.intake.md`，建立 `dossier.md` 與 `brief.md`。
5. 逐步執行 ingestion、clarification、spec、plan、review。
6. 只有在 review 可進入正式輸出時，才執行 package。
