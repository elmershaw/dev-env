# Maintaining dev-env

- For package, shell, or editor changes, update the saved files and the
  corresponding steps in [RESTORE.md](RESTORE.md). Apply changes to the live
  home directory only when requested.
- Keep personal agent preferences in [agents/AGENTS.md](agents/AGENTS.md).
  Document skill and CLI installation in [AI-HARNESS.md](AI-HARNESS.md).
  Keep the default setup usable before a provider is chosen.
- Save portable settings only. Exclude credentials, shell history, employer
  integrations, and machine-specific paths.
- Run `python3 check-restore.py` before committing. For behavior changes,
  verify the affected command in an isolated shell or temporary directory.
