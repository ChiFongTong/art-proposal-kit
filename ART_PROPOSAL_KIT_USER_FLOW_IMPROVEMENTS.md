# Art Proposal Kit 使用者操作流程改進紀錄

本文件記錄 Art Proposal Kit 從 v1 文件 Harness 進入 v0.0.1 CLI-assisted Harness 的使用者流程改進。

## 0. v0.0.1 One-time Usage 決策

一般使用者入口改為 uvx one-time usage：

```text
mkdir my-art-proposal
cd my-art-proposal
uvx --from git+https://github.com/<owner>/Art_Proposal_Kit.git@v0.0.1 art-proposal init --adapter codex
```

開發或尚未打 tag 時可用：

```text
uvx --from git+https://github.com/<owner>/Art_Proposal_Kit.git art-proposal init --adapter codex
```

決策邊界：

- `uvx` 是一般使用主入口。
- 不要求一般使用者先全域安裝 CLI。
- 不要求一般使用者執行 `python -m pip install -e .`。
- CLI 仍只做 scaffolding、check、navigation。
- CLI 不生成 proposal 內容、不呼叫 LLM、不取代 `art.review`。

## 1. 基本 init 入口

### 原問題

v1 使用者必須先要求 AI 工具讀取 `.art-proposal/constitution.md`、`.art-proposal/workflow.md` 與 commands，才能開始建立提案文件。

這會造成：

- 進入流程依賴 AI 對話，污染上下文。
- 初始化本身消耗 token。
- 新使用者不知道第一步該做什麼。
- 不同 agent 容易產生不一致的起手式。

### v2 決策

提前進入 CLI 工具化入口，並以 uvx one-time usage 作為主入口，但保持 CLI 邊界極窄：

```text
art-proposal init [--adapter codex|claude-code] [--force]
```

`init` 永遠初始化目前資料夾。每個資料夾就是一個 proposal workspace，且 `.art-proposal/` 只對應同一資料夾根目錄下的單一 proposal。

初始化後至少存在：

```text
.art-proposal/
dossier.md
brief.md
```

不再建立：

```text
proposal/
proposals/001-project-name/
```

## 2. 環境與文件完整性檢查

新增：

```text
art-proposal check [--json]
```

檢查內容：

- `.art-proposal/` 必要文件是否存在。
- `dossier.md` 與 `brief.md` 是否存在。
- 目前 workspace 建議下一個 command。
- `review.md` 是否 stale。
- `proposal.md` 是否 stale。

`check` 只做結構與流程導引，不取代 `art.review` 的品質審查。

## 3. Command Index

新增：

```text
art-proposal commands [--json]
```

以及：

```text
.art-proposal/commands/index.md
```

提供穩定的 command 對應表：

- `art.init`
- `art.check`
- `art.intake`
- `art.ingest`
- `art.clarify`
- `art.spec`
- `art.plan`
- `art.review`
- `art.package`

## 4. Context Budget

新增：

```text
.art-proposal/context-budget.md
```

目標是降低長提案與多輪審查時的 token 浪費，同時保留 grounding：

- 每次必讀 constitution、workflow、context budget、目前 command、`dossier.md`。
- 每階段只讀必要 agent/template/rubric。
- 長 source 文件優先經 `art.ingest` 摘要到 workspace 文件。
- `art.package` 只能使用 review 允許的內容。

## 5. 新專案與既有專案進入路徑

新 workspace 使用：

```text
art-proposal init
art-proposal check
```

既有 workspace 使用：

```text
art-proposal check
```

讓 CLI 依根目錄文件狀態建議下一步，例如 `art.intake`、`art.spec`、`art.plan`、`art.review` 或 `art.package`。

## Acceptance Criteria

- 使用者不用先請 AI 解釋流程，也能建立基本 workspace。
- 初始化後產物直接位於 workspace 根目錄。
- 不建立 `proposal/` 或 `proposals/`。
- 可選擇 agent adapter，例如 Codex 或 Claude Code。
- 初始化輸出包含下一步 prompt。
- `check --json` 可供 agent 或 CI 使用。
- command index 與實際 `.art-proposal/commands/*.md` 文件一致。
