# Art Proposal Kit

Art Proposal Kit 是給藝術家使用的提案工作包。它協助你把一個還在形成中的創作想法，逐步整理成可以討論、可以檢查、可以提交的計畫書。

它特別適合新媒體藝術、互動裝置、聲音作品、展演計畫、駐村申請、補助申請、畢業製作與需要技術規劃的創作 proposal。

你可以把它想成一個「提案工作室資料夾」：它不會替你決定作品方向，也不會自動替你寫完計畫書；它會幫你和 AI 助手保持有秩序的工作流程，避免 AI 把尚未確認的想法、藝術家案例、理論或技術承諾直接寫進正式文件。

## 這個工具解決什麼問題

很多人在用 AI 寫 proposal 時會遇到幾個問題：

- AI 很快寫出漂亮文字，但內容不一定是你真正想做的作品。
- 靈感、參考資料、技術限制、預算、場地條件混在同一段對話裡，之後很難追溯。
- AI 可能把「可能的方向」寫成「已確定的計畫」。
- 技術方案聽起來很完整，但不一定符合你目前能做到的能力、時間或資源。
- 到最後才發現 proposal 不符合徵件簡章、補助格式或提交條件。

Art Proposal Kit 的目標不是讓 AI 更會自由發想，而是讓 AI 更能被你約束、追溯與審查。

## 使用方式總覽

整體流程是：

1. 建立一個 proposal 工作資料夾。
2. 用 Art Proposal Kit 初始化這個資料夾。
3. 讓 AI 助手先整理你的初始想法，而不是直接寫正式 proposal。
4. 逐步補進資料、徵件簡章、參考作品、技術條件與預算限制。
5. 先產生藝術規格與製作計畫。
6. 做 review，確認內容有來源、技術可行、格式符合需求。
7. 最後才整理成正式 `proposal.md`。

## 你需要準備什麼

開始前不需要完整企劃書。你可以只有：

- 一段作品想法。
- 幾張草圖或作品描述。
- 一份徵件簡章或補助辦法。
- 一些你喜歡或不想靠近的藝術家、作品、媒介、理論。
- 你目前確定能使用的設備、技術、場地、預算或時間。

越早期的想法也可以使用。Art Proposal Kit 會先幫你把「已確認」「可能」「推測」「未知」「已排除」分開。

## 第一次使用

先建立一個新的資料夾。這個資料夾就是一份 proposal 的工作區。

```text
mkdir my-art-proposal
cd my-art-proposal
```

接著執行初始化。建議先使用「一次性使用」。這樣不會把工具安裝到本機，也比較不會增加日後管理、升級或移除的麻煩。只有當你確定會長期、頻繁使用 Art Proposal Kit 時，再考慮「安裝一次後反覆使用」。

### 選項 A：一次性使用

如果你只是想先建立一份 proposal 工作區，可以用 `uvx`。它會臨時下載並執行工具，不需要你先安裝整個專案。

目前 GitHub repo 是 [ChiFongTong/art-proposal-kit](https://github.com/ChiFongTong/art-proposal-kit)。

```text
uvx --from git+https://github.com/ChiFongTong/art-proposal-kit.git art-proposal init --adapter codex
```

如果你使用 Claude Code，可以改成：

```text
uvx --from git+https://github.com/ChiFongTong/art-proposal-kit.git art-proposal init --adapter claude-code
```

### 選項 B：安裝一次，之後直接使用

如果你會反覆準備 proposal，可以用 `uv tool install` 安裝一次。安裝後，你可以在任何 proposal 資料夾中直接使用 `art-proposal`。

如果只是偶爾使用，不建議直接裝在本機；請優先使用上面的 `uvx` 一次性方式，避免之後需要管理工具版本、升級或移除。

```text
uv tool install art-proposal-kit --from git+https://github.com/ChiFongTong/art-proposal-kit.git
```

安裝後使用：

```text
art-proposal init --adapter codex
art-proposal check
```

查看已安裝的 uv 工具：

```text
uv tool list
```

更新到目前 Git 版本：

```text
uv tool upgrade art-proposal-kit
```

不再使用時移除：

```text
uv tool uninstall art-proposal-kit
```

初始化後，你會看到工具顯示一段給 AI 助手的起始 prompt。把那段文字交給 Codex 或 Claude Code，就可以開始第一階段。

## 初始化後會看到什麼

資料夾會變成這樣：

```text
my-art-proposal/
  .art-proposal/
  dossier.md
  brief.md
```

你主要會編輯和使用的是根目錄的文件：

- `dossier.md`：保存所有創作脈絡、確認事項、未知問題、資料來源與決策紀錄。
- `brief.md`：短版方向摘要，讓後續階段快速理解作品目前的核心方向。

`.art-proposal/` 是工具內部使用的規則、模板、流程與審查標準。通常不需要手動修改。

請不要另外建立 `proposal/` 或 `proposals/001-*` 來放主要文件。每個資料夾就是一份 proposal。

## 最重要的文件：dossier.md

`dossier.md` 不是正式計畫書。它比較像你的提案資料庫。

它會保存：

- 你已經確認的作品方向。
- 還只是候選的想法。
- AI 根據對話推測出的內容。
- 目前缺資料、需要釐清的問題。
- 你已經排除、不希望再回到主方案的方向。
- 技術、預算、場地、時間、人力與維護限制。
- 參考資料和來源。
- 每次重要決定的紀錄。

正式 proposal 應該從這些已整理、可追溯的資料中產生，而不是直接從一次聊天生成。

## 資訊狀態怎麼分

Art Proposal Kit 會要求 AI 助手替重要資訊標示狀態：

| 狀態 | 意思 | 能不能進正式 proposal |
| --- | --- | --- |
| `confirmed` | 你已明確確認 | 可以 |
| `candidate` | 可能有用，但尚未確認 | 不可直接進主文 |
| `inferred` | AI 從資料或對話推測 | 不可直接當成事實 |
| `unknown` | 目前缺資料 | 需要釐清或保守處理 |
| `rejected` | 你已排除 | 不得再放回主方案 |

這個分類很重要。它可以避免 AI 把「聽起來合理」的內容寫成「你已經決定」。

## 完整工作流

### 1. Init：建立工作區

目的：建立一個乾淨的 proposal 工作資料夾。

你要做：

```text
uvx --from git+https://github.com/ChiFongTong/art-proposal-kit.git art-proposal init --adapter codex
```

會產生：

- `.art-proposal/`
- `dossier.md`
- `brief.md`

這一步不會寫正式 proposal，也不會替你生成創作內容。

### 2. Intake：整理最初的想法

目的：把你的初始想法整理成可以繼續工作的結構。

適合在這種時候使用：

- 你只有一段模糊的作品概念。
- 你有很多零散想法，但還沒有主軸。
- 你想先讓 AI 幫你整理，而不是直接寫申請書。

你可以給 AI：

- 作品想法。
- 想做的媒介或空間。
- 觀眾可能如何參與。
- 你不想做什麼。
- 目前已知限制。

AI 會更新：

- `dossier.md`
- `brief.md`

這一步結束後，你應該能看見：哪些內容已確認，哪些只是候選，哪些還需要問你。

### 3. Ingestion：放入資料與徵件簡章

目的：把外部資料整理進工作區，而不是讓 AI 憑印象使用。

適合放入：

- 徵件簡章。
- 補助辦法。
- 展場資訊。
- 技術規格。
- 預算表。
- 舊 proposal。
- 參考文章、藝術家、作品資料。

AI 會把資料整理到：

- `dossier.md`
- `research.md`
- `submission-brief.md`

這一步的重點不是寫漂亮文字，而是建立可靠來源。之後正式 proposal 才能知道哪些主張有根據。

### 4. Clarification：釐清關鍵問題

目的：在進入正式規格與製作計畫前，先處理會影響方向的大問題。

常見問題包括：

- 作品到底是裝置、表演、影像、聲音、網路作品，還是混合形式？
- 觀眾是觀看、操作、走入、對話，還是被感測？
- 技術部分哪些是你能自己完成的？
- 哪些需要合作、外包或降級方案？
- 預算、場地、時間、維護是否已經明確？
- 是否涉及資料收集、攝影、錄音、身體互動或安全風險？

AI 應該只問最關鍵的問題，不應該用大量問題打斷你。

### 5. Art Spec：形成藝術規格

目的：把作品方向整理成清楚的藝術規格，而不是直接寫申請書。

會產生：

- `art-spec.md`

它應該說清楚：

- 作品的核心命題。
- 媒介與形式。
- 觀眾經驗。
- 空間與感官關係。
- 哪些內容不是這件作品。
- 理論與參考資料是否已被確認。

這一步仍然不是最終 proposal。它是正式寫作前的創作規格。

### 6. Plan：技術與製作計畫

目的：確認作品不是只在文字上成立，也能在你的能力與資源內被製作。

會產生：

- `technical-plan.md`
- `production-plan.md`

內容會包含：

- 技術架構。
- 硬體、軟體、感測、投影、聲音、網路或資料流程。
- 製作時程。
- 預算分類。
- 場地需求。
- 測試與安裝方式。
- 風險與降級方案。

如果某個技術方案超出目前能力，它不應該被寫成主方案。它可以被放進合作需求、待研究項目或備案。

### 7. Review：審查

目的：在寫正式 proposal 前，先檢查內容是否可靠。

會產生：

- `review.md`

Review 會檢查四件事：

- 核心主張是否有來源。
- 技術與製作是否落在能力邊界內。
- proposal 結構是否清楚可信。
- 是否符合徵件、補助或提交格式。

如果 review 出現 `block`，就代表不能進入正式 proposal。你需要先回到前面的文件修正。

### 8. Package：產出正式 proposal

目的：在 review 允許後，才產生正式計畫書。

會產生：

- `proposal.md`

正式 proposal 只能使用已確認、已審查、可追溯的內容。未確認的候選方向、AI 建議、缺來源的理論或被 review 擋下的技術，不應該進入主文。

## 如何知道下一步

你可以隨時執行：

```text
uvx --from git+https://github.com/ChiFongTong/art-proposal-kit.git art-proposal check
```

它會告訴你目前工作區缺什麼，以及建議下一步做哪個階段。

如果你已經在本機安裝過，也可以直接用：

```text
art-proposal check
```

## 與 AI 助手一起使用

Art Proposal Kit 目前提供 Codex 與 Claude Code 兩種 AI 助手提示方式。

初始化時選擇：

```text
art-proposal init --adapter codex
```

或：

```text
art-proposal init --adapter claude-code
```

這個選擇只影響工具顯示給你的起始 prompt，不會改變你的 proposal 文件。

和 AI 助手工作時，建議使用這個節奏：

1. 先執行 `art-proposal check`。
2. 把建議的下一步階段交給 AI。
3. 請 AI 先讀 `.art-proposal/constitution.md`、`.art-proposal/workflow.md`、`.art-proposal/context-budget.md`。
4. 請 AI 讀取當前階段的 `.art-proposal/commands/art.*.md` 指引。
5. 讓 AI 更新根目錄的 proposal 文件。
6. 你確認或修正 AI 的整理。

請記住：AI 可以整理、比較、提醒風險，但作品方向與提交決策仍然由你決定。

## 常見情境

### 我只有一個很模糊的想法

從 `art.intake` 開始。讓 AI 先幫你分出已確認方向、候選方向和未知問題，不要要求它直接寫正式計畫書。

### 我已經有徵件簡章

先做 `art.ingest`。讓 AI 把簡章中的資格、字數、格式、期限、附件、評選重點整理進 `submission-brief.md`。

### 我怕 AI 編造理論或藝術家案例

把未確認的理論和案例保留在 `candidate` 或 `research.md`，不要讓它們直接進 `proposal.md`。正式主文只使用已確認或有來源的內容。

### 我的作品有技術風險

在 `art.plan` 階段處理。把高風險技術標成待驗證，並要求 AI 提出降級方案。

### 我想產出正式申請書

先完成 `art.review`。只有 `review.md` 允許整理正式文件時，才執行 `art.package`。

## 重要原則

- 不要一開始就要求 AI 寫完整 proposal。
- 不要把 AI 新提出的想法直接當成你的創作意圖。
- 不要把尚未確認的技術能力寫成已確定安排。
- 不要忽略徵件簡章、字數、格式、附件與截止日。
- 每次有重要決定，都應該回到 `dossier.md` 更新。

## 工具不做什麼

Art Proposal Kit 不會：

- 替你決定作品方向。
- 自動呼叫 AI。
- 自動完成正式 proposal。
- 管理多份 proposal。
- 連接 ComfyUI、TouchDesigner、Ableton 或硬體設備。
- 保證申請一定通過。

它提供的是一個清楚、可追溯、可審查的工作方法。

## 給維護者

本地開發可使用：

```text
python -m pip install -e .
python -m unittest discover -s tests
```

目前版本是 `0.0.1`。這是「一個資料夾對應一份 proposal」工作方式的第一個可試用版本。
