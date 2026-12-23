<img src="assets/logo.svg" alt="" width="96">

# finish-app

A skill for AI coding agents that adds the work left after an app works. It runs in any harness that loads `SKILL.md` skills, such as Claude Code, Codex, OpenCode, Cursor and Gemini CLI. It inspects your project, asks with checkboxes what to add, and builds only that.

You can pick from:

- **Pages**: About page, Setup page (first run), Help page, Tutorials
- **Links**: Repository, Website, Developer, Report a bug
- **Credits and legal**: Legal and open source licenses, Developer(s), Development line ("Made with ❤️ in X" or "Developed in X"), Support links (Buy Me a Coffee, GitHub Sponsors, Patreon, ...)
- **Look and feel**: Theming, App icon, Languages, Errors and screens (error, empty, loading, offline, not found)
- **Data and privacy**: Privacy (page and policy), Export, import and clear data, Permissions handling, In-app statistics
- **Updates and web**: Check for updates, Changelog, Marketing site
- **Project files**: README, LICENSE, CONTRIBUTING.md, Code of conduct, SECURITY.md, Issue and PR templates
- **Automation**: CI, Release workflow, Prerelease workflow for the platforms you choose, Executable signing, Dependabot

It also asks in which scheme to add them: one commit per feature on a new branch, one pull request per feature, one pull request for everything, or leave changes uncommitted. Only what you select is built.

## Install

Copy the `finish-app` folder into a skills directory your agent reads.

```bash
mkdir -p ~/.claude/skills ~/.agents/skills
cp -r skills/finish-app ~/.claude/skills/            # Claude Code
cp -r skills/finish-app ~/.agents/skills/            # Codex, Cursor, Gemini CLI, OpenCode, ...
```

Or copy it into `.agents/skills/` or `.claude/skills/` inside a project. Claude Code also installs it as a plugin:

```bash
claude plugin marketplace add ChoiceZero/finish-app-claude-skill
claude plugin install finish-app@choicezero-skills
```

The skill uses a multi-select question tool when your harness has one. Without one, it prints a numbered checklist instead.

## Use

Run `/finish-app` in your project where your harness supports skill commands, or ask: "get this app ready to publish", "what is my project missing?", "add beta releases on every push".

## Releases it sets up

| | Version | Notes list PRs since | Runs |
|---|---|---|---|
| Stable | `0.0.1`, `0.0.2`, ... | last stable | manually or on push |
| Prerelease | `0.0.2-beta.1` or `-nightly.1` | last prerelease | on push, nightly or manually |

Calendar versions and minor or major bumps also work. The version comes from git tags.

It asks which platforms to build for: Windows, macOS, Linux, Docker, Android, iOS or web. Certificates and passwords are always added by you, as GitHub secrets.

## Development

```bash
python3 tests/test_release.py
```

### Releasing

Git tags decide the next version.

1. Set the new version in `package.json` and `.claude-plugin/plugin.json`, add it to `CHANGELOG.md`, and merge.
2. Run **Release** in the Actions tab and choose patch, minor or major. It stops if the manifests do not match.

The release lists the pull requests merged since the last stable one and contains the skill as a zip.

For a test version such as `1.1.1-beta.1`, run **Prerelease** instead. It needs no version change and lists the pull requests since the last prerelease.

## Developer

[Unax Martinez Llorente (ChoiceZero)](https://github.com/ChoiceZero)

## Support

[![GitHub Sponsors](https://img.shields.io/badge/GitHub_Sponsors-bf3989?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/ChoiceZero)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy_Me_a_Coffee-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/ChoiceZero)

## License

[MIT](LICENSE)

---

Developed in the Basque Country, Spain
