# 1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE

Date: 2026-06-13

## Stage Identity

```text
package_code=1001_XIAOJIAO_STATE_DRIVEN_INTELLIGENCE_ENGINE_PACKAGE
stage_code=1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE
stage_name=Low Cost Suggestion Engine Rule Fixture
stage_type=suggestion_rule_fixture_only
final_status_target=XIAOJIAO_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE_PASS
runtime_change_allowed=false
ui_implementation_allowed=false
provider_model_call_allowed=false
```

## Purpose

Prove that most Xiaojiao prompts can be produced without LLM text generation:

```text
suggestion template + Work State data + attach_to object
```

1001C is a static fixture proof only. It does not implement a real Suggestion Engine, real Work State Manager, real Composer, production UI, backend route, provider/model call, database write, memory write, Feishu write, formal export, or classroom student runtime.

## Source Gate

1001C follows the accepted 1001B decision:

```text
decision=ACCEPT
caveat=FIXTURE_ONLY_NOT_REAL_ENGINE_IMPLEMENTATION
next_stage=1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE_PENDING_REVIEW
```

Source files:

- `docs/foundation/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B.md`
- `docs/foundation/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B.json`
- `docs/audit/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B_review_decision.md`
- `docs/audit/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B_review_decision.json`
- `samples/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B/work_state_composer_rule_fixture_1001B.json`

## Fixture Scope

1001C defines a static suggestion fixture at:

```text
samples/xiaojiao_low_cost_suggestion_engine_rule_fixture_1001C/low_cost_suggestion_rule_fixture_1001C.json
```

The fixture contains:

```text
work_state_snapshot
suggestion_templates
suggestion_cases
expected_outputs
boundary_flags
```

## Required Suggestion Families

### 1. Status Notice

Example:

```text
草稿已生成，要查看吗？
```

Required proof:

```text
template_id=status_draft_ready
source=structured_template
model_call_required=false
token_cost=0
attach_to=lesson object
```

### 2. Reminder

Example:

```text
周五的学习单建议今天生成。
```

Required proof:

```text
template_id=reminder_handout_due
source=structured_template
model_call_required=false
token_cost=0
attach_to=handout object
```

### 3. Gap Notice

Example:

```text
教材目录还没补，进度安排我会先标记待复核。
```

Required proof:

```text
template_id=gap_catalog_missing
source=structured_template
model_call_required=false
token_cost=0
attach_to=teaching_work_plan object
```

### 4. Onboarding Guide

Example:

```text
工作空间已建立，要先生成计划吗？
```

Required proof:

```text
template_id=guide_workspace_ready
source=structured_template
model_call_required=false
token_cost=0
attach_to=workspace object
```

### 5. Confirmation

Example:

```text
已确认，本周工作图谱现在可以生成。
```

Required proof:

```text
template_id=confirmation_week_graph_available
source=structured_template
model_call_required=false
token_cost=0
attach_to=weekly_work_graph object
```

## Suggestion Output Contract

Each suggestion output must include:

```json
{
  "suggestion_id": "sugg_status_draft_ready_L003",
  "family": "status_notice",
  "template_id": "status_draft_ready",
  "source": "structured_template",
  "attach_to": "lesson_G4_A2_L003",
  "teacher_text": "四年级第2课草稿已生成，要查看吗？",
  "actions": ["查看草稿", "稍后处理"],
  "model_call_required": false,
  "provider_called": false,
  "llm_escalation": false,
  "token_cost": 0
}
```

## Template Boundary

Templates may use simple slots:

```text
{lesson_label}
{due_day}
{artifact_label}
{gap_label}
{next_action_label}
```

Templates must not use:

```text
LLM-generated prose
full chat history
full Work State prompt
provider/model raw response
teacher-facing internal terms
```

## Teacher-Facing Language Boundary

Allowed concise terms:

```text
今天
草稿
学习单
教材目录
工作空间
本周工作图谱
已确认
```

Forbidden teacher-facing terms:

```text
主焦点
辅助对象
工作记录
状态
composer
payload
fixture
sufficiency gate
Jarvis
token
LLM
provider
```

## Hard Boundaries

```json
{
  "runtime_change_allowed": false,
  "ui_implementation_allowed": false,
  "real_frontend_modification_allowed": false,
  "provider_model_call_allowed": false,
  "database_write_allowed": false,
  "memory_write_allowed": false,
  "feishu_write_allowed": false,
  "formal_export_allowed": false,
  "classroom_student_runtime_allowed": false,
  "enter_1000F_allowed": false,
  "enter_1001D_allowed": false,
  "old_sealed_stage_modification_allowed": false,
  "full_repo_blind_rename_allowed": false
}
```

## Validation Requirements

- accepted 1001B review decision exists
- fixture contains the five required suggestion families
- every suggestion uses `source=structured_template`
- every suggestion has non-empty `template_id`, `attach_to`, `teacher_text`, and `actions`
- every suggestion has `model_call_required=false`, `provider_called=false`, `llm_escalation=false`, and `token_cost=0`
- no teacher-facing forbidden terms appear in suggestion text
- no provider/model, runtime, real UI, database, memory, Feishu, formal export, 1000F, or 1001D work is performed
- manifest and ZIP are aligned
- validator supports no-arg and `--root .`

## Next Stage

```text
next_stage=1001D_GENERATION_PIPELINE_CONTEXT_TRIMMING_FIXTURE_PENDING_REVIEW
```
