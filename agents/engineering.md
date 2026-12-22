# Engineering guidance

Read for implementation, infrastructure/configuration changes, code review, or development-process work. Apply alongside the current repository instructions; repository-specific commands and boundaries remain authoritative within the provider’s instruction hierarchy. This reference does not authorize publishing, deploying, or changing production.

## Project tooling

- Prefer mise for project toolchains, runtime versions, development dependencies, environment setup, and repeatable tasks. Inspect existing mise.toml, .mise.toml, and task definitions before adding tooling.
- Use mise tasks and mise exec where appropriate. Keep application/library dependencies in their ecosystem's manifests and lockfiles; mise manages the toolchain and task entry points.
- Follow an established repository setup; do not migrate projects or introduce redundant managers without a concrete need or a user request.

## Testing

- Focus tests on important behavior, meaningful regressions, critical paths, and consequential edge cases. Choose the smallest useful verification for the risk and scope of the change.
- Not every feature or low-impact edit needs new tests. Avoid tests that merely mirror implementation, duplicate existing coverage, or inflate coverage percentages.
- When a new test is warranted, inspect a nearby test for the same behavior and reuse existing fixtures, providers and interaction patterns. Assert the meaningful outcome; avoid ambiguous text queries or new scaffolding that duplicates the existing harness.
- Do not create a fleet of testing or review agents for routine work. Run relevant existing checks and required repository/CI gates; broaden testing when risk, failures, or unresolved concerns justify it.

## Development workflow

- Summarize passing checks with evidence references and reuse unchanged results; broaden verification when new failures or consequential uncertainty justify it.

- Define a coherent outcome and its acceptance criteria before choosing review checkpoints. Small implementation steps or commits do not each need a council; honor the user's requested review configuration.
- Resolve recurring terminology and behavior in the project's canonical documentation and existing shared helpers. Before adding recurring UI copy, find its existing semantic key and verify the action's behavior; reuse matching meanings rather than inventing local synonyms. Put only durable routing and operating rules in AGENTS.md; keep detailed procedures in skills.
- Use `development-retrospective` when asked to diagnose or improve the development process or reassess it after model changes. Apply authorized, reversible improvements, then evaluate real outcomes; preserve explicit research-only requests. Do not create recurring jobs or change model/reviewer settings implicitly.
