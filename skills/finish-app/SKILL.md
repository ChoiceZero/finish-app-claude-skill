---
name: finish-app
description: Take an app that works and add everything around it that a finished, publishable project needs. Asks with checkboxes which pieces to add, then builds them - about, help, setup and tutorial pages, licenses, credits, sponsor links, repository and bug report links, theming, app icon, languages, error screens, privacy, permissions, data export/import/clear, in-app statistics, update check, changelog, marketing site, README, CONTRIBUTING, code of conduct, CI, code signing, and release and prerelease workflows for the chosen platforms. Use it whenever the user wants to finish, polish, complete, open source, publish or launch an app, asks "what is my project missing", wants release/nightly/beta automation or signed builds, or asks for two or more of these pieces, even if they do not name the skill.
---

# Finish App

Turn a working app into a finished project. The user picks the pieces; you build only those, in the project's own style.

## Quick start

1. Inspect the repo (step 1).
2. Ask with checkboxes what to add (step 2), then only the details those choices need (step 3).
3. Build in the chosen scheme (step 4), verify (step 5), report (step 6).

## Step 1: Inspect

Find these before asking, so the questions carry real options and nobody is asked what the repo already says:

- Stack, package manager, build/test/lint commands, platforms shipped to
- UI toolkit, router, settings screen, existing components, i18n library
- What already exists from the lists below, and whether it is complete or a stub
- `git remote -v`, default branch, tags (`git tag --sort=-v:refname`), version in the manifest, commit style, existing workflows
- Author details in the manifest, LICENSE and git config
- Signs that the app is not ready: a core function that does not work, zero tests, placeholder ids (`com.example.app`), no lockfile. Tell the user with the first questions. Do not fix it unasked

An app with no UI (CLI, library, service) has no pages. Offer the matching form: `--version`/`about` output, `--help`, a docs file.

## Step 2: Ask what to add

Use your harness's question tool with multi-select checkboxes if it has one (in Claude Code, `AskUserQuestion` with `multiSelect: true`). Ask the three groups below in three calls, back to back; if the tool allows fewer questions or options per call, split them further. Put what you found in the option descriptions ("Exists, but has no install section"). Drop options that cannot apply, and drop ones that are already complete. Merge a group that shrinks to one option into a neighbour. In a group with room, add "None". In a full one, end the question with "(Other: none)".

If the user already named the pieces, do not ask for them again. Ask the scheme question from call 3 if they gave no scheme, together with the step 3 details.

**Call 1: what people see**

| Question | Options |
|---|---|
| Which pages should the app get? | About page · Setup page (first run) · Help page · Tutorials |
| Which links should the app show? | Repository · Website · Developer · Report a bug |
| Which credits and legal info? | Legal and open source licenses · Developer(s) · Development line ("Made with ❤️ in X") · Support links (Buy Me a Coffee, GitHub Sponsors, ...) |
| What about look and feel? | Theming · App icon · Languages · Errors and screens (error, empty, loading, offline, not found) |

**Call 2: what the app does, and project files**

| Question | Options |
|---|---|
| Which data and privacy features? | Privacy (page and policy) · Export, import and clear data · Permissions handling · In-app statistics |
| Which update and web features? | Check for updates · Changelog · Marketing site |
| Which project files? | README · LICENSE · CONTRIBUTING.md · Code of conduct |
| Which repository extras? | SECURITY.md · Issue and PR templates · Dependabot |

**Call 3: automation and scheme**

| Question | Options |
|---|---|
| Which automation? | CI · Release workflow · Prerelease workflow · Executable signing |
| In which scheme should I add everything? (single choice) | One commit per feature on a new branch (Recommended) · One pull request per feature · One pull request for everything · Leave changes uncommitted |

The scheme answer is the user's permission to commit, and for the PR options to push. Nothing else is. Without a git repo or remote, offer only the schemes that can work.

**No multi-select question tool?** Print the same lists as a numbered `[ ]` checklist, ask for the numbers, and end your turn. In plain chat put all open questions, step 3 included, in one message with defaults marked, since each round costs the user a wait. If nobody can answer (automated run), use what the prompt states, take the recommended option for the rest, and list those assumptions in the report.

## Step 3: Ask the details

Ask only for what the selection needs and the repo does not reveal. Batch up to 4 per call, or as many as the tool allows; free text arrives through "Other".

| Chosen | Ask |
|---|---|
| Any page | Where pages live: offer the places this app really has (settings section, menu, route, footer) |
| Development line | Wording ("Made with ❤️ in X" or "Developed in X") and the place |
| Developers | Names, roles, links. Public email only if they want one |
| Website link | The URL, unless the marketing site is being added |
| Report a bug | Where reports go: GitHub issues, email, form |
| Theming | Light, dark and system (Recommended), or more themes, and the accent color |
| App icon | Existing artwork, or draw a simple one from the app's colors and subject |
| In-app statistics | Which numbers. Recommend figures from the user's own data, kept on the device |
| Support links | Which services (checkboxes), then the handle for each, and where to show them |
| LICENSE | Which license. Recommend from the dependencies. If one exists, keep it |
| Languages | Which languages |
| Marketing site | Host (GitHub Pages, ...), domain |
| Code of conduct, SECURITY.md | Contact for reports |
| CI, release or prerelease workflow | **Always ask which platforms to build for**, then the other questions in [references/releases.md](references/releases.md) |
| Executable signing | Per chosen platform, which certificate the user has or wants: [references/signing.md](references/signing.md) |

Never invent a handle, name, place, email, domain or legal claim. A made-up sponsor link can send money to a stranger. If a value stays unknown, leave that item out and say so. A visible gap in the report is better than a `TODO` shipped to users.

## Step 4: Build

Read the matching sections of [references/features.md](references/features.md). For workflows, read [references/releases.md](references/releases.md) and start from its bundled files. For signing, read [references/signing.md](references/signing.md).

Order matters, since later pieces show earlier ones:

1. LICENSE, developers, support links: the facts, stored once
2. Languages, theming, app icon: so new pages are translatable and themed from the start
3. App pages and their links, licenses, data features, permissions, statistics, update check, changelog
4. Errors and screens, then privacy: they cover everything added before
5. CI, release workflows, signing
6. README, CONTRIBUTING, code of conduct, marketing site: they describe the result

With one commit or PR per feature, add the About page before the credits and links that appear on it, so each step works alone.

Keep app name, version, repo URL, website, developers and support links in one place that the About page, footer and site all read. If the manifest already holds a value, read it from there.

Use the app's own components, router and strings. New pages should look like the original author made them. Add a dependency only where features.md says one is worth it.

For one pull request per feature: branch each from the default branch when independent, and stack only where one needs another. Say in the PR which it needs.

## Step 5: Verify

- Run the project's build, tests and linter. Open the new pages if the app can run here.
- Lint the workflows with `actionlint`. If it is missing, try `uvx --from actionlint-py actionlint`. If that fails too, say they were not linted.
- With a release workflow: run `python3 .github/scripts/release.py plan --channel stable` (and the prerelease channel) and check that the version is the one the user expects.
- Search the changes for `TODO`, `example.com`, `your-name`, `{{` and `[INSERT`.
- Check that every link added resolves. Links to a repo that is not published yet cannot, so list them. If a handle or repo the user gave returns 404, keep it but put that first in the report: someone else could register the name and collect the money.

A workflow is only proven by a run on GitHub. Do not trigger a release to test it: that publishes. Suggest the first manual prerelease as the test.

## Step 6: Report

Keep it short:

1. What was added, with file paths, in the chosen scheme
2. What was skipped and which value is missing
3. What only the user can do: enable GitHub Pages, create the sponsor account, buy certificates and add signing secrets, start the first prerelease

## Anti-patterns

| Avoid | Do | Why |
|---|---|---|
| Adding unselected pieces "while here" | Mention them in the report | The checklist is the scope |
| Typing license or code of conduct text from memory | Fetch it (see features.md) | Legal text must be exact |
| Hand-written dependency license list | Generate it at build time | It is wrong after the next install |
| Version number typed into the About page | Read the build version | It goes stale at the first release |
| Replacing an existing README or LICENSE | Extend it | The author's words and legal terms are theirs |
| Help text about features the app lacks | Describe what the code does | Wrong help is worse than none |
