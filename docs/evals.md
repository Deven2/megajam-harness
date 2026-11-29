# Evals

Evals check that a natural request reaches the right skill. They build a temporary workspace with your tool's generated files, send the prompt headless with the fast model, and inspect which skill or subagent ran. Shell, edit and MCP tools are unavailable, so nothing real is touched.

## Running

```
python tools/h.py eval --vendor claude --cases changed
python tools/h.py eval --vendor codex --cases all
python tools/h.py eval --vendor claude --cases ship-spanish-artist
```

`changed` runs only the cases whose skill, case file or delegated subagent differs from `origin/dev`. A change under `core/instructions/` runs every case, because shared instructions can move any routing decision. Evals spend your own plan's usage, so `contribute` runs just those.

Cases run in parallel, six at a time, each in its own workspace. Set `HARNESS_EVAL_WORKERS` to change that. A failing case runs up to three times, so one unlucky answer from the fast model does not block a merge, while a real routing problem still fails every time, and the report shows `attempts`. Reaching the skill's own subagent directly, such as `git-shipper` for `ship`, counts as reaching the skill. The subagent is read from the skill's "Delegate to the `<agent>` subagent" line.

## Writing a case

Add `evals/cases/<name>.toml`:

```toml
prompt = "ya termine el modelo del barril, subilo al repo"
expect_skill = "ship"
forbid_skills = ["release"]
max_turns = 3
```

`max_turns` defaults to 3. `files` lists empty stand-ins created in the workspace, for prompts about work that should already exist, such as a finished model. Other fields: `expect_agent`, `expect_no_skill`. Prompts may be in any language, because people will talk to the agents in any language.

## Why not `claude plugin eval`

It has richer graders and MCP mocks, but it only runs on Claude Code. Pablo uses Codex and needs to run the same cases before contributing.

## Levels of checking

| Check | Where | Cost |
| --- | --- | --- |
| `h validate` | Locally and in CI | Free |
| Unit and flow tests | Locally and in CI | Free |
| Evals | Locally | Plan usage |
