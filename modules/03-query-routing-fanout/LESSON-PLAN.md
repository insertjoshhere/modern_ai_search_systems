# Day 3 Lesson Plan — Learned Query Routing & Fan-Out

> Skeleton only: headings and section stubs. Fill each `[...]` with content
> later. Timetable and block durations: [daily timetable](../../resources/daily-timetable.md).

## At a glance

- **Era:** 3 — Learned Query Routing & Fan-Out
- **Goal in one line:** [move the intelligence into the router — decide where to look and split hard questions]
- **Labs:** [3.1 Decompose & fan-out] · [3.2 Cost-aware routing]
- **Prerequisites:** [Day 2; a working retriever to route to]
- **Module README:** [./README.md](./README.md)

## Learning objectives

By end of day the learner can:

1. [Explain routing as a decision policy over backends]
2. [Decompose a complex question into parallel sub-queries]
3. [Recombine fan-out results into one answer]
4. [Relate MoE/tool routing and speculative fan-out to the same idea]
5. [Add a cost/latency budget and frame routing as an RL problem]
6. [State the wall — static pipelines can't recover from junk — that motivates Day 4]

## Concept coverage map

Every Era 3 concept, how it's taught, and where. Timings are a guide; coverage
is not cut to fit them (see [coverage > clock](../../resources/daily-timetable.md#coverage-comes-before-the-clock)).

| Concept | How | Block |
|---------|-----|-------|
| Routing as a decision policy; heuristic vs. learned | [lecture] | Concept 1 |
| Source selection (SQL / vector / web / tool) | [lab] | Concept 1 → Lab 1 |
| Query decomposition & sub-query planning | [lab] | Concept 1 → Lab 1 |
| Fan-out / scatter-gather & recombination | [lab] | Concept 1 → Lab 1 |
| Mixture-of-Experts & tool routing (same idea) | [demo] | Concept 1 |
| Speculative fan-out (and diffusion fan-out) | [lecture] | Concept 2 |
| Routing as RL: states, actions, reward = quality − cost | [lecture] | Concept 2 |
| Cost/latency budgeting | [lab] | Concept 2 → Lab 2 |

## Lessons

Each concept is a separate file in [`./lessons/`](./lessons) with a one-paragraph summary:

1. [Routing as a decision policy](./lessons/01-routing-policy.md) · [lecture]
2. [Source selection](./lessons/02-source-selection.md) · [lab]
3. [Query decomposition](./lessons/03-decomposition.md) · [lab]
4. [Fan-out & recombination](./lessons/04-fan-out.md) · [lab]
5. [Mixture-of-Experts & tool routing](./lessons/05-moe-tool-routing.md) · [demo]
6. [Speculative & diffusion fan-out](./lessons/06-speculative-diffusion-fanout.md) · [lecture]
7. [Routing as an RL problem](./lessons/07-routing-as-rl.md) · [lecture]
8. [Cost & latency budgeting](./lessons/08-cost-budgeting.md) · [lab]

## Opening & orientation (9:00–9:20)

- [Recap Day 2's wall: one lookup isn't enough]
- [Today: deciding where to look, and splitting the question]
- [Goal and the two labs]

## Concept block 1 (9:20–10:30) — Routing & decomposition

### Routing as a decision policy [lecture]
- [What a router decides: what to ask, where, in what order]
- [Heuristic routers vs. learned routers]

### Source selection [lab]
- [Choosing SQL vs. vector vs. web/tool per sub-query; lead-in to Lab 1]

### Query decomposition [lab]
- [Breaking a complex question into answerable sub-questions]

### Fan-out / scatter-gather [lab]
- [Running sub-queries in parallel; recombining results; lead-in to Lab 1]

### Mixture-of-Experts & tool routing [demo]
- [The same routing idea applied to sub-models and to APIs]
- [Demo: a tiny MoE-style gate routing inputs to experts]

## Break (10:30–10:45)

## Lab 1 (10:45–12:15) — Decompose & fan-out

- **Lab:** [link to labs/<lab-3.1>]
- [Split a multi-part question; route each sub-query to a backend]
- [Run sub-queries in parallel; recombine]
- **Checkpoint:** [answer covers all sub-parts with correct backend per sub-query]
- **Instructor notes:** [mock backends so no live APIs needed]

## Lunch (12:15–13:15)

## Concept block 2 (13:15–14:15) — Paying for routing

### The cost of naive routing [lecture]
- [Latency and wasted compute from eager fan-out]

### Speculative & diffusion fan-out [lecture]
- [Speculative execution; when running extra sub-queries early pays off]
- [Diffusion-style parallel fan-out, briefly — where the field is going]

### Routing as an RL problem [lecture]
- [States, actions, reward = answer quality − cost/latency]
- [Why this framing motivates Lab 2's budget]

### The recovery wall [lecture]
- [Static pipelines pass junk downstream — sets up Day 4's re-query loop]

## Break (14:15–14:30)

## Lab 2 (14:30–16:00) — Cost-aware routing

- **Lab:** [link to labs/<lab-3.2>]
- [Add a latency/compute budget to the router]
- [Meet a quality target under a budget cap]
- **Checkpoint:** [quality target held under the cap]
- **Instructor notes:** [how to simulate backend latencies/costs deterministically]

## Wrap-up & bridge to tomorrow (16:00–16:45)

- [Debrief: routing finds evidence but doesn't answer]
- [Discussion prompts: which questions must be decomposed?]
- **The wall:** [we have evidence from many places but no synthesized, cited answer — set up Day 4]

## Materials & setup

- [Mock backends / labeled query set]
- [Latency-cost simulation config]

## Instructor notes

- [Timing risks: decomposition lab can sprawl — cap sub-query count]
- [Common sticking points: recombination ordering; budget accounting]
- [Stretch options: learned router over the heuristic one]
