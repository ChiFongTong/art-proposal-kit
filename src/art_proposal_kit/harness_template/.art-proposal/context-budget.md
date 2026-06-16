# Context Budget

本文件定義 Art Proposal Kit 每階段應讀取的最小上下文。目標是保留 grounding 與可審查性，同時避免每輪都把整個 workspace 載入 AI context。

## Always Read

任何 command 開始前都必須讀取：

1. `.art-proposal/constitution.md`
2. `.art-proposal/workflow.md`
3. `.art-proposal/context-budget.md`
4. 目前要執行的 `.art-proposal/commands/art.*.md`
5. `dossier.md`，若存在

## Stage-specific Reading

| Command | 必讀 | 視需要讀取 |
| --- | --- | --- |
| `art.intake` | `templates/dossier.md`, `templates/brief.md` | 使用者初始筆記 |
| `art.ingest` | `agents/context-curator.md`, `templates/submission-brief.md`, `rubrics/grounding-gate.md` | 使用者提供的來源文件 |
| `art.clarify` | `brief.md` | `submission-brief.md`, `research.md` |
| `art.spec` | `agents/creative-director.md`, `templates/art-spec.md`, `rubrics/grounding-gate.md` | `brief.md`, `research.md` |
| `art.plan` | `agents/technical-producer.md`, `templates/technical-plan.md`, `templates/production-plan.md`, `rubrics/capability-gate.md` | `art-spec.md`, `research.md` |
| `art.review` | `agents/gate-reviewer.md`, all rubrics, `templates/review.md` | all proposal source files that exist |
| `art.package` | `agents/proposal-editor.md`, `templates/proposal.md`, `review.md` | approved source files only |

## Long Source Handling

- 長篇徵件簡章、理論文章、技術文件與先前提案應先經 `art.ingest` 摘要到 `dossier.md`、`research.md` 或 `submission-brief.md`。
- 除了 `art.ingest` 與 `art.review`，其他階段應優先讀整理後的 workspace 文件，而不是反覆全文讀取原始來源。
- 若來源內容與 `dossier.md` 衝突，必須回到來源與使用者確認，不得直接覆寫 confirmed claim。

## Package Constraint

`art.package` 只能使用 `review.md` 允許的內容。未確認的候選方向、AI 建議、blocked gate 項目與缺來源的理論，不得進入 `proposal.md` 主文。
