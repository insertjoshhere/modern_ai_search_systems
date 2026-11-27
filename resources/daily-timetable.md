# Daily timetable

Every day of the bootcamp follows the same shape, so instructors and learners
always know where they are. Each day's `LESSON-PLAN.md` fills these blocks with
era-specific content.

Default day runs **9:00–16:45** (roughly "9 to 5" with a buffer). See
[Shifting the day](#shifting-the-day) for an 8:00 start.

## Coverage comes before the clock

The block times below are a **guide, not a cap**. Every concept in an era's
module README gets taught that day — nothing is cut to finish on time. If a day
runs long, it runs long; carry the overflow into the evening or the next
morning's opening. The daily schedule exists to pace the day, not to limit what
is covered.

Not every concept needs a full build. Each day's two labs cover the core
techniques hands-on; the remaining concepts are taught as **demos /
walkthroughs** — a short instructor-led runnable example or a worked trace —
so coverage stays complete without adding labs. The lesson plans tag each
concept as **[lab]**, **[demo]**, or **[lecture]**.

## Time blocks

| Time | Block | Duration | Purpose |
|------|-------|----------|---------|
| 9:00–9:20   | Opening & orientation       | 20 min | Recap yesterday's wall; frame today's era and goal |
| 9:20–10:30  | Concept block 1             | 70 min | Core mechanism of the era (the "how it works") |
| 10:30–10:45 | Break                       | 15 min | — |
| 10:45–12:15 | Lab 1 (foundational)        | 90 min | Build the era's core technique by hand |
| 12:15–13:15 | Lunch                       | 60 min | — |
| 13:15–14:15 | Concept block 2             | 60 min | Where it hits a wall; the applied / production angle |
| 14:15–14:30 | Break                       | 15 min | — |
| 14:30–16:00 | Lab 2 (applied)             | 90 min | Build the applied or "meets production" variant |
| 16:00–16:45 | Wrap-up & bridge to tomorrow| 45 min | Debrief, discussion prompts, name the next wall |

Totals: ~5h teaching + lunch + two breaks ≈ 7h45m of clock time.

## Shifting the day

- **8:00–15:45 start:** subtract one hour from every time above.
- **Shorter day (half-day per era):** keep Concept block 1 + Lab 1, move
  Concept block 2 + Lab 2 to the following morning. This turns the week into a
  ~10-session part-time track without changing content or day boundaries.
- **Instructor-led vs. self-paced:** self-paced learners can treat the block
  durations as soft estimates; the ordering is what matters.

## Lesson-plan skeleton

Each `LESSON-PLAN.md` uses these sections, in order, mapped onto the blocks
above:

1. **At a glance** — day's era, one-line goal, the two labs, prerequisites.
2. **Learning objectives** — what the learner can do by the end of the day.
3. **Concept coverage map** — a table of every concept in the era's README with
   how it's taught (**[lab]** / **[demo]** / **[lecture]**) and in which block.
   This is the guarantee that nothing is dropped.
4. **Opening & orientation (9:00–9:20)**
5. **Concept block 1 (9:20–10:30)** — a subheading per concept, each tagged.
6. **Lab 1 (10:45–12:15)** — link to the lab, checkpoints, instructor notes.
7. **Concept block 2 (13:15–14:15)** — a subheading per concept, each tagged.
8. **Lab 2 (14:30–16:00)** — link to the lab, checkpoints, instructor notes.
9. **Wrap-up & bridge (16:00–16:45)** — debrief, discussion prompts, the next wall.
10. **Materials & setup** — what to have ready (including demo notebooks).
11. **Instructor notes** — timing risks, where to absorb overflow, sticking points.

### Tagging concepts

- **[lab]** — built hands-on in one of the day's two labs.
- **[demo]** — instructor-led runnable example or worked trace (10–20 min); no
  full build, but learners see it run.
- **[lecture]** — explained with slides/diagram; no code (usually theory,
  framing, or a research pointer).

Every concept in the README must appear in the coverage map with one of these
tags. If a concept would otherwise be dropped for time, it becomes a **[demo]**
or **[lecture]** — it is never cut.
