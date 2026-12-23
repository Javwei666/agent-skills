---
name: agent-ops-review
description: Run complex, multi-step agent work with discipline: plan by risk, debug by root cause, and verify with fresh evidence before claiming done. Use for long tasks, debugging, refactors, migrations, incident fixes, 复盘, or whenever a task could silently fail. Includes failure learning and memory hygiene without a second memory system.
---

# Agent Ops Review

Adapted 2026-12-21 with methods from the superpowers plugin in
github.com/openai/plugins (brainstorming, writing-plans,
systematic-debugging, verification-before-completion,
dispatching-parallel-agents), rewritten in our own words. The user's standing
rule still wins: when they name a goal or tool, run it for real first
and do not pre-refuse or silently downgrade — the clarify/plan steps
below scale with risk and never become a reason to stall a clear,
small, reversible request.

## Clarify and plan before building

- Classify the request first and say which path it is: a quick
  feasibility probe (output is an answer, throwaway code is fine), a
  bounded change to something that already exists (short design in
  chat, then build), or a new system / restructure (clarify, compare
  approaches, write the design down before building). When unsure
  between two paths, take the heavier one; hidden complexity found
  mid-task upgrades the path, never downgrades it.
- For creative or ambiguous work, surface intent, requirements and
  the chosen approach to the user before committing to a build; simple
  tasks are where unexamined assumptions waste the most work, but the
  design for a small task can be two sentences, not a document.
- For multi-step work, write the plan before executing: files or
  deliverables each step touches, steps small enough that each ends
  in an independently checkable result, and how each step is
  verified. Split independent subsystems into separate plans.
- Execute the plan step by step, verifying as you go. Stop and ask
  rather than guess when blocked, when the plan has a critical gap,
  or when verification keeps failing; revisit the plan when the user
  changes direction instead of forcing through.

## Before complex work

- List the deliverables from the request structure itself, so the final check covers every item asked for rather than only the parts that were easy to inspect.

- Name the foreseeable failure modes, the evidence that would prove success, the assumptions about time, price, permission and data source, and the check for each one.

- Fix acceptance criteria before execution, and keep the person or subagent who checks the result from quietly moving the criteria afterwards.

- Record each delegated task with its owner, deliverable and open questions, and reconcile every open item before reporting completion.

## Debugging: root cause before fixes

Four phases, in order; do not propose a fix before phase 1 is done,
especially under time pressure or after several failed attempts.

1. Investigate: read the full error, reproduce reliably, check what
   changed recently, and in multi-component systems log what enters
   and leaves each boundary once to see where it breaks. Trace a bad
   value back to where it originates and fix it there, not at the
   symptom.
2. Pattern: find a similar working example, read the reference
   implementation fully, and list every difference from the broken
   case, however small.
3. Hypothesis: state one specific cause, test it with the smallest
   possible change, one variable at a time.
4. Fix: address the root cause, then re-run the original failing
   case to prove it. If three fixes in a row fail, stop patching and
   question the architecture or assumptions with the user.

## Parallel delegation boundaries

- Dispatch parallel subagents only for genuinely independent problem
  domains: no shared state, no sequential dependency, each
  understandable without the others' context. Related failures or a
  need to see the whole system means one agent, sequentially.
- Each subagent gets a self-contained brief (task, outcome,
  constraints, facts it needs) and never inherits the parent
  transcript; the parent keeps coordination and final verification.
- A subagent's success report is not evidence: check the actual
  files, diffs or outputs before claiming completion.

## Before delivery

- Report the result, the verification evidence, what remains untested, the remaining risk and any decision still needed from the user.

- Reopen saved outputs and confirm they match the latest request, especially after a correction that touches several versions.

- Distinguish a successful tool call from a delivered result, and a prepared draft from a sent message or a completed booking.

- Keep the report as short as the risk allows, because a heavy gate on a simple task costs more than it saves.

- Evidence before claims: before saying anything is done, fixed or
  passing, name the command or check that proves it, run it fresh in
  full, read the whole output including exit code, and only then
  claim it — with the evidence. A previous run, a partial check, or
  "should work" is not verification. For a bug fix, the proof is the
  original symptom now passing; for requirements, a line-by-line
  checklist against the request.

## Learn from failure and success

- Record a failure as symptom, root cause, evidence, fix and the preventive check that would catch it next time, without storing secrets or sensitive values.

- Promote a method to a skill only when it has at least two steps, a clear result, verified evidence and boundaries the next conversation can follow.

- Track skill health by version and recent pass or fail evidence, pause automatic recommendation after two consecutive failures, and restore a fixed skill only after it passes the failing case and a control case.

- Update the same memory entry when a preference changes, keep timestamps and sources, and surface expired or conflicting memory as candidates for the user to confirm.

- Execute a forget request immediately through the existing forget flow, without a waiting period or a second memory store to clean.

- Review rules and skills from time to time for effect and cost, and merge or retire mechanisms that duplicate built-in memory, scheduling or review.

- Never edit global rules, long-term memory structure or third party code automatically, and never send review content to an external model without the user's explicit consent.
