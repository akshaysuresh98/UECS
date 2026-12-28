# Reviewer guide: compare the plan with the code that exists

Use when a new specification, audit, or AI-written plan meets a codebase that already works.

## Rules

- Read the code before you accept any line of the plan. Start from the ways in ([reading the code, step 1](../references/code-reading.md#step-1-map-before-you-judge)).
- The code shows what is true today. The plan shows what someone wants. Neither wins by default, so name each clash and let the owner decide.
- Prefer to strengthen what works. A replacement needs the four items in ARCH-02.
- Change nothing. This pass ends in a table.

## Clash table

| Plan says | Code does today (file and line) | Clash | Keep, change, or replace | Why |
|---|---|---|---|---|

Fill one row for each point where they differ, and for each thing the plan builds that already exists. Mark rows that you inferred and did not run.

## Report

1. Clashes that would break something that works, first.
2. What the plan asks for that is already there.
3. What the plan leaves out that the code depends on.
4. Decisions for the owner, numbered.
