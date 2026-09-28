# Default Policies

Every workflow names three policies under `runtime`. These are their default values. A workflow
or stage may set a tighter limit; it may not remove a limit.

Tell the user the limits in force before the first stage runs.

retry/v1 owns every attempt, retry and backtrack limit, and its `counting` and `on_limit`
sections say how they are counted and what happens at a limit. budget/v1 covers run-wide
resources only.

## retry/v1

```yaml
policy: retry/v1
# Owns every attempt, retry and backtrack limit. budget/v1 owns run-wide resources only.
defaults:
  stage_max_attempts: 3
  same_failure_max: 2
  workflow_max_retries: 8
  workflow_max_backtracks: 3
precedence:
  - A stage's policy.max_attempts replaces stage_max_attempts for that stage.
  - A stage's policy.same_failure_max replaces same_failure_max for that stage.
  - A workflow or stage may tighten a limit; it may not loosen or remove one.
counting:
  attempt: Every execution of a stage is one attempt, whether it was entered first, by retry, or by backtrack.
  attempts_are_cumulative: A stage's attempt count never resets within a run, including when a backtrack re-enters it.
  retry: A retry decision adds one to workflow retries and one attempt to the retried stage.
  backtrack: A backtrack decision adds one to workflow backtracks and one attempt to the target stage.
  same_failure: Counted per stage, per failure_signature, across the whole run.
  after_backtrack: The stage that requested the backtrack runs again after the target passes, and that run is a new attempt of that stage.
on_limit:
  stage_attempts_exhausted: Do not run the stage again. Decide human_gate, asking whether to raise that stage's limit or stop.
  backtrack_target_exhausted: Do not take the backtrack. Decide human_gate with the same question for the target stage.
  same_failure_max_reached: Do not retry. Decide backtrack when an allowed upstream stage is the root cause, otherwise human_gate.
  workflow_retries_or_backtracks_exhausted: Apply budget/v1 on_exhaustion.
rules:
  retry_requires:
    - failure_reason
    - failure_evidence
    - changed_strategy
  do_not_retry_when:
    - permission_missing
    - destructive_action_requires_human
    - requirements_conflict_requires_human
    - retry_budget_exhausted
  escalate_when:
    - same_failure_repeats
    - no_new_strategy_available
    - upstream_artifact_is_root_cause
```

## budget/v1

```yaml
policy: budget/v1
# Run-wide resource ceilings. Attempt, retry and backtrack limits live in retry/v1 only.
defaults:
  max_workflow_transitions: 20
  max_tool_calls: 100
  token_budget: null
  cost_budget: null
on_exhaustion:
  deterministic_success_already_proven: complete_if_all_terminal_gates_pass
  otherwise: human_gate_or_fail
```

## human-gates/v1

A `human_gate` decision names one of these gates, asks the user one question with explicit
options, and waits. The agent that raised the gate never answers it.

```yaml
policy: human-gates/v1
default_gates:
  - id: product_scope_change
    reason: Material product scope or acceptance criteria change.
  - id: brand_direction_change
    reason: Material subjective brand direction change after approval.
  - id: destructive_action
    reason: Destructive filesystem, data, or repository operation.
  - id: destructive_database_migration
    reason: Destructive or irreversible schema/data migration.
  - id: production_deployment
    reason: Production deployment or release action.
  - id: external_publication_or_send
    reason: External publication, message sending, or irreversible submission.
  - id: skill_install
    reason: Installing a third-party Skill changes what the agent reads in every later session.
  - id: permission_escalation
    reason: Additional account, system, or secret access is required.
  - id: business_policy_conflict
    reason: Conflicting requirements require a human policy decision.
human_decision_schema:
  gate_id: ""
  question: ""
  allowed_options: []
  selected_option: null
  decided_by: null
  decided_at: null
```
