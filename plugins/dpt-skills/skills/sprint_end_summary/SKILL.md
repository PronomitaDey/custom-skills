---
name: dpt-sprint-end-summary
description: Create an end-of-sprint summary for the DPT team covering what shipped, what slipped, metrics, and risks. Use whenever the user asks for a sprint summary, sprint recap, sprint review notes, sprint demo prep, "what did we ship this sprint", or mentions a sprint like FY26Q1.1 for DPT, even if they don't say "summary". Sprints are named like FY26Q1.1.
---

# DPT Sprint End Summary

Audience: Engineering Manager, Technical Program Manager, Product Manager, and tech leads. They know the team and domain, so skip basic context, but they were not in every standup. Write for fast scanning and decision-making.

## Inputs
- Jira project key: DPT. Sprints are two weeks.
- Sprint naming: FY<yy>Q<quarter>.<n>, for example FY26Q1.1. Each quarter has 6 sprints (2 per month), so n runs 1-6. After FY26Q1.6 comes FY26Q2.1, and after FY26Q4.6 comes FY27Q1.1.
- Use the sprint the user names. If none is given, use the most recently closed DPT sprint, chosen by end date from Jira rather than computed from today's date. Use the previous 2-3 closed sprints for trends.

## Gather data
Use whatever Jira, GitHub, and Slack tooling is available in this environment (MCP servers, the `gh` CLI, etc.).
1. Jira (DPT): all issues in the sprint with type, status, assignee, story points, epic, labels, whether added after sprint start, and all comments posted during the sprint dates.
2. GitHub: PRs merged in the sprint dates, matched to DPT keys. Use them to confirm "done" work and to catch merged work with no ticket.
3. Slack (optional): incidents, launches, or escalations in the team channel during the sprint.

If a source is unavailable, say so in one line and continue.

## Points and partial credit
- Done tickets earn 100% of their points.
- Tickets not Done earn partial credit based on progress described in comments posted during this sprint:
  1. Read the sprint's comments and linked PRs, and estimate the percentage of the ticket's work completed in this sprint.
  2. Credited points = story points x percentage. Round to the nearest 0.5.
  3. Count only work done in this sprint, not progress from earlier sprints, so nothing is double counted when the ticket carries over.
  4. If comments give an explicit figure ("about 60% done"), use it. Otherwise infer from concrete evidence (PRs merged, sub-tasks finished, tests passing) and say it is an estimate.
  5. If there are no comments or evidence, credit 0% and flag the ticket as "no update posted".
- Never credit more than 90% on a ticket that is not Done.
- Show every partial credit in the "Partial credit" table so reviewers can challenge it.

## Output structure

**1. Headline (2-3 sentences)**
What the sprint achieved, committed vs. credited points, and overall health with the main reason.

Health thresholds, based on completion % (credited / committed points):
- Green: 85% or more
- Yellow: 70-85%
- Red: below 70%

**2. Delivered**
Grouped by epic or theme. One line per item: outcome first, then the DPT key. Mark anything user-visible or needed by a downstream team.

**3. Partial credit**
Table: Ticket | Points | % credited | Credited points | Evidence (one line from the comments or PRs). Flag estimates and tickets with no update.

**4. Not completed**
Table: Ticket | Status | Reason (blocked / descoped / underestimated / carried over) | Remaining work | Plan.

**5. Scope changes**
Items added or removed mid-sprint, and why.

**6. Metrics**
- Committed vs. credited points and completion %
- Carryover count
- Bugs opened vs. closed
- Unplanned work as a share of credited points
- Trend vs. the last 2-3 sprints, if available

**7. Risks, blockers, and dependencies**
Each with an owner and what is needed to resolve it. Flag cross-team dependencies explicitly for the TPM.

**8. Technical notes for tech leads**
Tech debt taken on or paid down, notable design decisions, incidents or on-call load, and reliability or architecture impacts.

**9. Next sprint focus**
Three bullets max, tied to roadmap commitments where known.

## Conventions
- Credit people by name for notable work.
- Never invent numbers. If data is missing, write "not available".
- No ticket-speak in the headline.
- Keep it to about one page, excluding the partial credit table. Offer an "exec cut" (headline, metrics, risks only) if asked.
