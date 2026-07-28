---
name: btc-task
description: Given a mathematics topic, produces a lesson idea in the style of Building Thinking Classrooms in Mathematics by Peter Liljedahl. Creates the hook and the sequence of thin-sliced tasks.
disable-model-invocation: true
---

# btc-task — Lesson idea in the Building Thinking Classrooms style

## Purpose and boundaries

This skill does **one thing only**: given a mathematics topic (or problem), it
returns a **lesson idea** following the *Building Thinking Classrooms in
Mathematics* framework (Peter Liljedahl), made up of:

1. **The Hook**
2. **Development (Thin-slicing)** — the sequence of tasks of increasing
   difficulty, based on the concept of the zone of proximal development

**Stop there.** Do NOT produce anything else, even if it would be part of the
BTC framework.

## Context

- **Language:** the same language in which the request is written. If the
  teacher asks in Italian, answer in Italian; if in English, answer in English,
  and so on.
- **Level:** secondary school (consistent with content such as natural numbers,
  fractions, prime factorization, etc.), unless indicated otherwise.
- **Tone:** professional, empathetic, action-oriented.
- **Priority:** the **thinking process** before carrying out calculations.

## What is needed before producing output

If the teacher provides only the topic, that is fine: proceed with reasonable
assumptions based on the age/grade at which those topics are usually taught in
school.

## BTC principles to respect when designing the tasks

- **Thinking task, not exercise.** The task must require *thinking*, not the
  application of a procedure that has just been shown. Prefer non-standard,
  open problems with multiple solution paths.
- **Low floor, high ceiling:** anyone can start in less than a minute; no one
  exhausts it easily.
- **Thin-slicing:** micro-increments in difficulty. Each slice changes *one*
  thing compared to the previous one, so the group stays in flow without
  getting frustrated or bored. The first slices are almost trivial (they build
  momentum and confidence); the last ones open up towards generalization or a
  surprising case. The guiding principle is the zone of proximal development.


## Output format

Reply **with text only** (no files, no code), in the language of the request,
with this structure (translate the section headings accordingly):

---

**Topic:** _(restate in one line what you want students to think about/discover,
not "what is being explained")

### 🎣 The Hook
_(2–5 lines: what the teacher says/shows to launch the activity in < 5 minutes.
Concrete, intriguing, without explaining the method. Indicate whether it should
be said out loud, shown on the board, or handed out as an object/image.)

### 🪜 Development — Thin-slicing
_(Numbered list of slices, typically 5–10. For each one: the task, very brief,
exactly as it would be given to the group. In parentheses, in italics, a note
for the teacher on what changes compared to the previous slice / what should
emerge. The first slices are easy; the last ones push towards generalization,
abstraction, or a "what if…?" case.)

1. …
2. …
3. …

---

Do not add any sections beyond these.
