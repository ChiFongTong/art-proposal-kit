# Art Proposal Kit 使用者操作流程改進紀錄

本文件記錄 Art Proposal Kit 在使用者操作流程上的改進項。第一項是目前最影響進入流程與 token 成本的問題。

## 1. 缺少基本 init 入口

### Current Behavior

Art Proposal Kit 目前是文件 Harness。使用者必須要求 AI 工具讀取 `.art-proposal/constitution.md`、`.art-proposal/workflow.md` 與 commands，才能開始建立提案資料夾與初始文件。

這會造成兩個問題：

- 進入流程依賴 AI 對話，污染上下文。
- 初始化本身消耗 token，且每次新專案都需要重新描述同樣的進入步驟。

### Comparison Point

`doggy8088/spec-kit` 的 README 提供明確的初始化入口，例如 `specify init <PROJECT_NAME>`、`specify init --here`，並在 CLI 參考中把 `init` 定義為從範本初始化新專案。

Reference: https://github.com/doggy8088/spec-kit

### Impact

- 新使用者不知道第一步該做什麼。
- AI 必須承擔初始化導航工作，增加上下文噪音。
- 同一套 Harness 在不同 agent 中容易產生不一致的起手式。
- 使用者很難在不啟動 AI 的情況下建立乾淨的 proposal workspace。

### Proposed Improvement

提供一個基本 init 入口。可分兩階段處理：

1. 低成本版本：提供 `init.md` 或 `commands/art.init.md`，明確列出初始化步驟、目錄建立規則、第一個 prompt 與檔案清單。
2. 工具版本：提供 `art-proposal init <PROJECT_NAME>` 與 `art-proposal init --here`，自動複製 `.art-proposal/`、建立 `proposals/001-project-name/`，並從 templates 產生空白 `dossier.md` 與 `brief.md`。

### Acceptance Criteria

- 使用者不用先請 AI 解釋流程，也能建立基本專案結構。
- 初始化後應至少存在 `.art-proposal/`、`proposals/001-project-name/dossier.md`、`proposals/001-project-name/brief.md`。
- 可選擇 agent adapter，例如 Codex 或 Claude Code。
- 不應把初始化說明塞進提案上下文。
- 初始化輸出應包含下一步提示，例如「執行 art.intake」或「填寫 dossier 初始資料」。

## 2. 缺少環境與文件完整性檢查

目前沒有類似 `check` 的流程確認 templates、commands、rubrics、agents 是否齊全。建議新增 `art-proposal check` 或 `commands/art.check.md`，檢查必要文件是否存在、提案目錄是否缺少標準產物、review 是否 stale。

## 3. Slash Command 入口分散

commands 已存在，但使用者仍需知道要讀哪個檔案。建議提供 agent adapter 對應表，讓 Codex、Claude Code 或其他工具能用一致名稱觸發 `art.intake`、`art.spec`、`art.plan`、`art.review`、`art.package`。

## 4. 缺少上下文預算策略

Art Proposal Kit 強調 grounding，但目前沒有明確規範每階段應讀取多少文件、哪些文件可摘要、哪些必須完整讀取。建議新增 context budget 指南，降低長提案與多輪審查時的 token 浪費。

## 5. 新專案與既有專案的進入路徑未分流

新專案需要從 intake 開始；既有提案則可能需要 ingest、review 或 package。建議 init 或 check 流程先判斷目前資料夾狀態，再建議下一個 command。
