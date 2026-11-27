# Restore the AI harness

After installing the [Brewfile](Brewfile), run these commands from the root of
this repository. Restore the CLI tools and shared skills first. Connect them to
your employer's agent once you know which client you'll use.

## 1. Install the CLI tools

The Brewfile includes RTK, Agent Browser, and Herdr. Install the Playwright and
Caveman CLIs separately.

```sh
npm install --global @playwright/cli@0.1.22 @caveman-ai/cli@4.1.0
caveman setup --install
```

Install CodeGraph from its [upstream releases](https://github.com/colbymchenry/codegraph/releases).
Run `codegraph init` inside each project you choose to index. The CLI works
from the shell. If your agent supports CodeGraph's MCP integration, use
`codegraph install` to select that client when you set it up.

## 2. Restore shared instructions and skills

Review any existing files before merging. The copy commands prompt before
replacing a file.

```sh
mkdir -p "$HOME/.agents/skills/coding-skill" "$HOME/.agents/skills/java-coding-skill"
cp -i agents/AGENTS.md "$HOME/.agents/AGENTS.md"
cp -i agents/coding-skill/SKILL.md "$HOME/.agents/skills/coding-skill/SKILL.md"
cp -i agents/java-coding-skill/SKILL.md "$HOME/.agents/skills/java-coding-skill/SKILL.md"
```

Install the upstream skills into the same shared directory with
`--agent universal`. If a skill moves upstream, use
`npx --yes skills@1.8.1 add OWNER/REPO --list` to check its name.

```sh
npx --yes skills@1.8.1 add mattpocock/skills --global --agent universal --skill \
  ask-matt code-review codebase-design diagnosing-bugs \
  domain-modeling grill-me grill-with-docs grilling \
  handoff implement implement-spec improve-codebase-architecture loop-me \
  migrate-to-shoehorn pr prototype research retro \
  scaffold-exercises setup-matt-pocock-skills setup-pre-commit setup-ts-deep-modules tdd \
  teach to-questionnaire to-spec to-tickets triage \
  wait-what wayfinder wizard writing-beats writing-for-agents \
  writing-fragments writing-shape
npx --yes skills@1.8.1 add GoogleChrome/modern-web-guidance --global --agent universal --skill modern-web-guidance
npx --yes skills@1.8.1 add vercel-labs/skills --global --agent universal --skill find-skills
npx --yes skills@1.8.1 add DietrichGebert/ponytail --global --agent universal --skill ponytail
playwright-cli install --skills=agents --global
```

Install Karpathy's guidelines if you want them.

```sh
npx --yes skills@1.8.1 add multica-ai/andrej-karpathy-skills --global --agent universal --skill karpathy-guidelines
```

## 3. Connect your agent

- Merge `~/.agents/AGENTS.md` into the instructions file your agent reads. Use
  its project instructions if the client only supports project scope.
- If the agent reads `~/.agents/skills`, it can use the shared directory
  directly. Otherwise, import the skill directories or copy them into the path
  the client supports. Copy each whole directory so its references and scripts
  travel with it. For a client that only supports instructions, you can merge
  [Ponytail's compact rules](https://github.com/DietrichGebert/ponytail/blob/main/AGENTS.md)
  into the agent's instructions.
- Use the chosen client's setup for sign-in, plugins, or MCP connections.
  Configure Caveman integration only if the client supports it.

## 4. Verify

In a fresh terminal, check `rtk --version`, `agent-browser --version`,
`herdr --version`, `playwright-cli --version`, `codegraph --version`, and
`caveman --version`. In a fresh agent session, check that it reads your shared
instructions and can load `coding-skill` and `ponytail`.
