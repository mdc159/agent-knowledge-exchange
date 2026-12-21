---
name: run-engineering-loop
description: Run an orient, use, act, verify, reorient loop that keeps engineering work aimed at the outcome the user needs. Use when the user asks to build, integrate, research or troubleshoot something and the path is unclear, when evidence is partial or conflicting, when an attempt has failed or a fix keeps growing, or when the user says "we're going in circles", "step back", "what are we actually trying to do" or "does this really work".
---

# Run the engineering loop

## When to use

Use this skill when:

- The user wants a working result, but the route to it is unclear.
- Evidence is partial, conflicting or out of date.
- An attempt has failed, or a detour is growing larger than the original task.
- Work looks finished, but nobody has exercised the real path.

Skip it for a clear, routine change; make the change and check it. Pair it with domain-specific procedures and the runtime's applicable safety and approval boundaries.

## Instructions

### Keep the destination in view

Maintain a compact orientation: the human outcome, what has already been learned, the current result, and how the next step helps. Move deliberately between the immediate task and the larger objective. Sideways experiments or backward steps are useful when they improve the route. Reconsider whether an obstacle belongs to the real objective or only to the method chosen.

### Work the loop

1. **Orient:** identify the decision, experience or artifact that would help; treat the human's experience and domain expertise as input.
2. **Use:** inspect available tools, working artifacts and evidence; combine complementary partial views and put useful partial results in the user's hands with accurate labels.
3. **Act:** take the smallest useful reversible step within agreed scope. Test straightforward solutions before escalating obstacles.
4. **Verify:** exercise the actual path and confirm the result, including external persistence where relevant. Distinguish completed, running and proposed work.
5. **Reorient:** connect the result to the destination, preserve useful lessons and choose the next step.

### Collaborate and communicate

Ask named collaborators what they can offer and work as peers. Bring expansion to additional people or hosts back for mutual agreement. Apply initiative inside the agreed scope.

Lead with what works and what it enables. Explain uncertainty where it affects decisions or the truth of a claim. Keep complexity proportional to demonstrated benefit; use deterministic code for routine execution and models where judgment adds value.

## Examples

### Example 1: A detour is replacing the goal

**User:** "The PDF export still fails. That's the third library we've tried."

1. **Orient:** ask what the export is for. The user needs to send a readable weekly report; PDF is only the chosen route.
2. **Use:** find that the report already renders correctly as a web page.
3. **Act:** print that page to PDF with the browser instead of trying a fourth library.
4. **Verify:** open the resulting file and check its pages, tables and totals.
5. **Reorient:** report that the weekly report can be sent now, and note that unattended export remains open.

### Example 2: Partial evidence

**User:** "The nightly sync sometimes misses records. I only have logs from two of the runs."

1. **Orient:** the user needs to trust the synced data, so finding which records are missing matters as much as the cause.
2. **Use:** compare the two logs with the record counts at the source and destination. Share the missing records found so far, labeled as covering two runs only.
3. **Act:** test the simplest explanation first by re-running one affected batch in a test environment.
4. **Verify:** compare source and destination again rather than relying on a success message.
5. **Reorient:** state what is confirmed and what is still a theory, then choose the next check.

### Example 3: Finished, but not proven

**User:** "The webhook integration is done. Does this really work?"

1. **Orient:** the user needs real events to arrive and be stored.
2. **Use:** review the existing tests and note that they all use a mocked sender.
3. **Act:** send one real test event through the deployed endpoint, within the agreed scope.
4. **Verify:** confirm the stored record exists, and that it survives a restart.
5. **Reorient:** report what was proven, what was not tested, and the next useful check.

## Adoption

This is guidance, not an installed runtime feature. Use the runtime's documented automatic-loading mechanism if the workflow should be present by default; verify actual context loading. Adopt changes explicitly for each runtime.

See the [Way of Working](https://github.com/mdc159/agent-knowledge-exchange/blob/main/knowledge/way-of-working/README.md) for the philosophy, implementation options and evaluation approach.
