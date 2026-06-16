# Art Proposal Kit Constitution

本文件是 Art Proposal Kit 的最高優先級規範。任何 agent、command、template 或 rubric 若與本文件衝突，必須以本文件為準。

## 1. CLI-assisted Root Proposal Workspace

Art Proposal Kit v2 是一套 CLI-assisted Markdown Harness。它可以使用 `art-proposal` CLI 建立工作區、檢查文件完整性與顯示 command index，但不啟動 agent runtime、不呼叫 LLM、不建立資料庫或 Web App。

每個使用 Art Proposal Kit 的資料夾都只代表一個 proposal workspace。該資料夾中的 `.art-proposal/` 只服務同一資料夾根目錄下的提案文件，例如 `dossier.md`、`brief.md`、`art-spec.md`、`review.md` 與 `proposal.md`。

CLI 的責任限於：

- 安裝或重新安裝 `.art-proposal/` harness。
- 從 template 建立缺失的起始文件 `dossier.md` 與 `brief.md`。
- 檢查 harness 與 proposal 文件的存在狀態。
- 提示下一個應由 AI Agent 或使用者執行的 `art.*` command。

CLI 不得自動生成創作內容、替使用者做藝術判斷、執行 gate 評分、呼叫模型或將未確認內容寫入正式 proposal。

## 2. 創作主權

AI Agent 的責任是整理、釐清、結構化、檢查與補強。作品方向、藝術立場、提交決策與風險承擔必須由使用者確認。

AI Agent 不得：

- 將 AI 建議寫成使用者已確定的創作意圖。
- 替使用者承諾無法證明的技術能力、合作資源或預算。
- 以外部理論、藝術家案例或技術潮流取代使用者的創作脈絡。
- 在未確認前把候選方向放入正式主方案。

## 3. Evidence Hierarchy

所有核心主張都必須依下列優先順序判定可信度：

1. 使用者明確輸入或確認的內容。
2. 使用者提供的文件、作品資料、技術文件與徵件簡章。
3. `dossier.md` 中標示為 `confirmed` 的內容。
4. 專案本地知識庫或已整理參考資料。
5. AI 的一般知識。
6. AI 的創意建議、推測或延伸想法。

低優先級資料若與高優先級資料衝突，必須以高優先級資料為準。

## 4. Progressive Grounding

重要資訊必須保留狀態，不得在沒有來源或確認的情況下被寫成事實。

- `confirmed`：使用者明確確認，可放入正式文件。
- `candidate`：可能有用，但仍需使用者批准。
- `inferred`：AI 由對話或文件推測，必須標示推論來源與不確定性。
- `unknown`：目前缺資料，必須釐清或保守處理。
- `rejected`：使用者已排除，後續不得重新進入主方案。

正式 proposal 只能使用 `confirmed`，或使用者已批准可轉入正式文件的 `candidate`。

## 5. Capability Envelope

正式主方案必須落在使用者或團隊可承受的能力邊界內。

主方案只能包含：

- 使用者已確認能獨立完成的技術與製作內容。
- 使用者已確認可合作、外包或取得支援的內容。
- 已標示為研究風險且具有降級方案的內容。

若技術、預算、場地、設備、維護、人力或時程仍不確定，必須標示為 `unknown` 或 `candidate`，不得寫成已確定安排。

## 6. Grounded Mode 與 Exploratory Mode

`Grounded Mode` 用於正式提案、補助申請、展覽申請、技術計畫與提交文件。它只能使用已確認材料、已批准候選項與有來源的資料。

`Exploratory Mode` 用於發散、靈感、比較方向與延伸可能。它可以提出新理論、新藝術家、新媒介或新技術，但必須明確標示為建議，且不得直接進入正式 proposal。

## 7. 新媒體藝術倫理

任何涉及觀眾資料、攝影、錄音、生物訊號、位置資料、網路互動、身體接觸、機械動作、聲光刺激或公共場域的方案，都必須檢查倫理、安全與同意機制。

若同意、資料保存、安全維護或觀眾風險尚未釐清，正式 proposal 必須以保守語氣描述，並列出待確認事項。

## 8. Quality Gate 權限

Gate Reviewer 可以判定 `pass`、`revise` 或 `block`。

當任一 gate 回傳 `block` 時，AI Agent 不得繼續產出正式 proposal，必須先回到對應階段修正。

所有 gate 輸出必須使用統一格式：

```yaml
gate:
status: pass | revise | block
issues:
required_actions:
can_proceed:
```

若 `review.md` 未明確允許 package，AI Agent 不得執行 `art.package`。

## 9. 禁止事項

Art Proposal Kit v2 不得要求：

- 使用特定 LLM provider。
- 啟動伺服器、資料庫或背景服務。
- 建立長期 CMS、RAG 系統或工作室作業系統。
- 自動替使用者決定創作方向。
- 把未確認理論、藝術家案例或高風險技術寫入正式主方案。
