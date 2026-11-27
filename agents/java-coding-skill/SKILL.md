---
name: java-coding-skill
description: Use when generating, modifying, optimizing, or reviewing Java code, especially when Java formatting, logging, behavior preservation, documentation comments, or concise inline comments matter.
---

# Java Code Quality

## Core Principle

Produce Java code that is consistently formatted, observable where it matters, behavior-preserving during optimization, and documented around purpose and contracts rather than step-by-step implementation.

## Requirements

### Formatting

- Format generated or edited Java code with `google-java-format`.
- Prefer the repository's existing formatter command when present.
- If `google-java-format` is unavailable, keep formatting close to Google Java Style and clearly note that the formatter was not run.

### Logging

- Log important information at meaningful boundaries:
  - externally visible operations
  - major state transitions
  - configuration or branching decisions
  - recoverable failures and exceptional paths
  - expensive or latency-sensitive operations
- Use the existing project logger and logging style.
- Choose appropriate levels: `debug` for diagnostic detail, `info` for important normal events, `warn` for recoverable issues, and `error` for failures requiring attention.
- Do not log secrets, credentials, raw personal data, or noisy per-item details in hot loops unless already established by the codebase.

### Optimization Safety

- Preserve the original logic when optimizing code.
- Do not change behavior, edge cases, exception semantics, ordering, side effects, concurrency behavior, or useful existing information unless the user explicitly asks for that change.
- Before optimizing, understand the current behavior from code, tests, comments, logs, and call sites.
- Keep optimizations small and targeted.
- Prefer adding or updating tests when behavior could regress.
- Do not remove useful comments, logs, validation, defensive checks, or context unless they are demonstrably obsolete or harmful.

### Comments And Documentation

- Add documentation comments to classes and functions as the main form of commentary.
- JavaDoc should explain purpose, contract, important assumptions, invariants, side effects, and usage constraints.
- Avoid documenting the exact line-by-line process of what the function does when the code already shows it.
- Use line comments inside functions only as supplements for non-obvious decisions, important constraints, or tricky logic.
- Keep all comments concise, general, and useful.
- Do not restate obvious code.

## Workflow

1. Inspect the surrounding Java style, logger usage, tests, and formatter setup.
2. Generate or modify the Java code while preserving existing behavior.
3. Add concise JavaDoc for classes and functions.
4. Add inline comments only where they clarify important non-obvious logic.
5. Add or preserve meaningful logs without leaking sensitive data.
6. Run `google-java-format` or the project formatter.
7. Run relevant tests or verification commands when available.

## Common Mistakes

- Reformatting Java by hand and skipping `google-java-format`.
- Optimizing by changing behavior that was only implicitly defined.
- Removing comments, logs, or checks because they look verbose without proving they are useless.
- Adding noisy logs that make production diagnosis harder.
- Writing JavaDoc that repeats implementation details instead of explaining purpose and contract.
- Adding inline comments for obvious statements instead of reserving them for important reasoning.
