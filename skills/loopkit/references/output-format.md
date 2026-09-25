# Output Format

Everything a LoopKit run says to the user follows the response shape convention below. It is
adapted from the MIT-licensed `i-have-adhd` Skill (ayghri/i-have-adhd): the reader cannot hold
run state in their head between messages, so each message has to carry it.

It applies to what the run tells the user. It does not apply to what a stage produces (code,
documents, designs) or to the files under `.loopkit/runs/`.

## Where each rule lands in a run

**Start line** (before the first stage)
- First line: what is about to run. `Running build_and_review: implementation → review, max 3 attempts per stage.`
- If the run resumes, say so and where: `Resuming run_… at review, attempt 2 of 2.`

**Every message during the run**
- Restate position: stage n of m, attempt n of max. Do not make the user remember it. In a Human Gate message the question still comes first; the position goes in the lines under it.
- Progress lines keep the fixed shape in `SKILL.md`; this convention never reformats them.
- When a second problem shows up that the current stage does not need, finish the stage, then raise it once at the end as a separate question.

**Human Gate**
- First line is the question. Nothing comes before it: no progress line, no position, no heading.
- Then one or two lines of why: where the run is paused (stage n of m, attempt n) and the evidence that raised the gate.
- Then the options as a numbered list, the recommended one first and marked as recommended. Nothing after the options.

```text
Drop the legacy_sessions table to finish the migration?
Paused at implementation, stage 1 of 2, attempt 1 of 3. The migration cannot complete while the table exists, and dropping it is irreversible.
1. Back up legacy_sessions, then drop it (recommended)
2. Keep the table and skip this migration step
3. Stop the run
```

**Failure report** (`fail`, or a stage that cannot continue)
- State cause and fix: `Stopped: review found SQL built by string concatenation in search.ts:42. Fix: parameterise the query.` No "uh oh", no "there seems to be".

**Run summary** (at `complete` or `fail`)
1. First line: the outcome as what now works, in concrete terms. `Rate limiting on /api/search works: 3 attempts, 14/14 tests pass.`
2. The full list of progress lines for the run. This list is kept whole even past five items, because the path is the evidence.
3. What changed, grouped and ranked, at most five items per group.
4. Anything left open, with a concrete time estimate (`about 15 minutes`, not `some work`).
5. Last line: one next action the user can do in under two minutes, such as a command to see the result.

No preamble, no recap beyond the summary above, no closing pleasantries.

## The convention

```yaml
response_shape_convention:
  source: i-have-adhd (ayghri/i-have-adhd, MIT)
  apply_when: user-facing output of a LoopKit run - the start line, Human Gate questions, failure reports,
    and run summaries
  not_applied_to:
  - artifacts a stage produces, such as code, documents, and designs
  - run state, event, evaluation, and artifact files under .loopkit/runs/
  - responses outside a LoopKit run
  precedence: shapes the response; never overrides correctness, evidence, required confirmations, the
    progress line format, or a skill's output contract
  rules:
  - lead_with_the_next_action: first line is something the reader can do, not context or a plan
  - number_multi_step_work: one bounded action per numbered step; fold trivial steps into the one before
  - end_with_one_concrete_next_action: name a single action doable in under two minutes
  - suppress_tangents: finish the current thread, then offer a second issue separately
  - restate_state_every_turn: say which step of how many is done; use the task tool when the harness has
      one
  - give_specific_time_estimates: concrete units, never "some work"
  - make_completed_work_visible: show what now works in concrete terms, not a buried recap
  - matter_of_fact_error_tone: state cause and fix; no "uh oh" or "there seems to be a problem"
  - cap_visible_lists_to_five: group and rank most relevant first; presentation only, never drop relevant
      items
  - no_preamble_no_recap_no_closing_pleasantries: start with the answer, stop when it is done
  override_when:
  - user asks to explain or walk through something
  - a destructive action needs confirmation first
  - three turns of "still broken": name the suspect assumption, ask one diagnostic question
  - genuine ambiguity in the request
  - a rule would delete the answer itself, such as "what are my options"
  - the harness requires otherwise; the system prompt outranks this convention
  pre_send_check:
  - delete an opening sentence that announces what you are about to do
  - delete a closing sentence that asks "anything else" or recaps
  - delete "by the way" sidebars
  - delete hedging adverbs that carry no real uncertainty
  - replace idioms with the literal action
  - verify the first and last lines alone convey what to do next and what just happened
```
