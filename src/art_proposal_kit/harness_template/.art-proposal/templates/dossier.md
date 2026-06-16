# Living Dossier

本文件保存提案的動態上下文。它不是正式計劃書，而是所有 agent 判斷創作脈絡、能力邊界、資料來源與決策歷程的共同資料層。

## Project

```yaml
project_id:
title:
stage: early_concept | developing | proposal_ready | submitted
owner:
last_updated:
```

## State Ledger

每個重要資訊都應以此格式記錄。

```yaml
- id:
  claim:
  status: confirmed | candidate | inferred | unknown | rejected
  source:
    type: user_input | user_document | submission_call | local_reference | ai_suggestion | inference
    ref:
    location:
  confirmed_by:
  usable_in: dossier | research | art_spec | technical_plan | production_plan | proposal | not_usable
  risk: low | medium | high | unknown
  notes:
  last_updated:
```

## Confirmed Direction

### Artistic Direction

- 

### Medium and Format

- 

### Audience Experience

- 

### Theory and References

- 

## Candidate Direction

候選內容可保留，但不得直接進入正式 proposal。

- 

## Inferred Items

AI 推論必須標明推論來源與不確定性。

- 

## Unknowns

必須釐清或保守處理的項目。

- 

## Rejected Items

已排除內容不得重新進入主方案。

- 

## Capability Envelope

### Artist Can Do Independently

- 

### Experimental but Plausible

- 

### Needs Collaboration or Outsourcing

- 

### Out of Scope

- 

### Budget, Time, Venue, Maintenance

```yaml
budget_range:
production_time:
venue:
equipment:
maintenance:
constraints:
```

## Evidence Register

```yaml
- id:
  claim:
  source_type:
  source_ref:
  status:
  usable_in:
```

## Decisions

### Accepted

- 

### Rejected

- 

### Pending

- 

## Change Log

```yaml
- date:
  change:
  source:
```

