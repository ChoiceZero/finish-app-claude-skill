<img src="assets/logo.svg" alt="" width="96">

# finish-app

A [Claude Code](https://claude.com/claude-code) skill for the work left after an app works. It inspects your project, asks with checkboxes what to add, and builds only that.

You can pick from:

- **App**: about, setup, help and tutorial pages, open source licenses, developers, "Made with ❤️ in X", links (repository, website, developer, report a bug), support links, theming, app icon, languages, error and empty screens, privacy, permissions, data export/import/clear, statistics, update check, changelog
- **Project**: README, LICENSE, CONTRIBUTING, code of conduct, security policy, issue templates, marketing site
- **Automation**: CI, release and prerelease workflows for the platforms you choose, executable signing, Dependabot

## Install

```bash
cp -r skills/finish-app ~/.claude/skills/
```

Once this repo is on GitHub, it also installs as a plugin:

```bash
claude plugin marketplace add ChoiceZero/finish-app-claude-skill
claude plugin install finish-app@choicezero-skills
```

## Use

Run `/finish-app` in your project, or ask: "get this app ready to publish", "what is my project missing?", "add beta releases on every push".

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
