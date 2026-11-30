# dpt-skills

Claude Code marketplace for DPT team skills. This repo is the source of truth:
merging to `master` is the release.

## Install (each engineer, once)

```
/plugin marketplace add <git-url-of-this-repo>
/plugin install dpt-skills@dpt-skills
```

Use the full git URL of this repo on your GitHub Enterprise Server. Then invoke the skill by asking
for a sprint summary, or directly as `/dpt-skills:dpt-sprint-end-summary`.

## Getting updates

- Manual: `/plugin marketplace update dpt-skills`, then `/reload-plugins`.
- Automatic: run `/plugin`, open Marketplaces, select `dpt-skills`, and enable auto-update
  (off by default for third-party marketplaces). For a private repo, git credentials must work
  non-interactively on the user's machine.

`plugin.json` deliberately has no `version` field, so every commit to `master` counts as a new version.
If you later want controlled releases, add a `version` and bump it when you want users to update.

## Adding or changing a skill

1. Create `plugins/dpt-skills/skills/<skill-name>/SKILL.md` (folder name = `name` in frontmatter).
2. Run `python3 scripts/validate.py` locally.
3. Open a PR. CI runs the validator. Merge to `master` to publish.

## Prerequisites for the sprint skill

The skill reads Jira (project DPT), and optionally GitHub and Slack. Each user's Claude Code needs the
relevant MCP servers or CLIs configured (for example the Atlassian MCP server and `gh`).
