# Release and prerelease workflows

Contents: [Questions](#questions) · [Platforms](#platforms) · [Naming](#naming) · [Release notes](#release-notes) · [Install the files](#install-the-files) · [Stamp the version](#stamp-the-version) · [Pitfalls](#pitfalls)

## Questions

Ask with your harness's question tool (multi-select checkboxes where supported), only for the workflows chosen, in two calls.

**First: which platforms should the workflows build for?** Always ask, also for CI alone, even if the repo hints at an answer, unless the user already named them. If nobody can answer, use the platforms the repo already targets. Use checkboxes, two questions in one call (or a numbered checklist if the tool has none):

- Desktop and server: Windows · macOS · Linux · Docker image
- Mobile and web: Android · iOS · Web

Offer only what the stack can build, and note in the description what the repo already targets. Name what a platform costs: macOS and iOS need Apple accounts to ship, and macOS minutes cost more in private repos. If only one platform is possible (a website, a pure Python package), say which one instead of asking. In the same call, ask for the processor types (x64 · ARM64) if a desktop platform is possible, and for the package formats if the stack offers several.

**Then: names and triggers.** Show the user their real next version in the options.

1. **How should releases be named?** `0.0.1, 0.0.2, ...` (Recommended) · Calendar `2026.1.1` · Other. Existing tags decide the default: continue their convention.
2. **How should prereleases be named?** `0.0.2-beta.1` · `0.0.2-nightly.1` · Other (`rc`, date based)
3. **When should a stable release run?** Manually (Recommended) · On push to the default branch · Other (release branch, tag)
4. **When should a prerelease run?** On push to the default branch (Recommended) · Every night · Manually

Recommend manual stable plus prerelease on push: every merge becomes testable, and a person decides what users get. If the user wants both on push, point out that each push then makes a stable release and a prerelease of the same code. Suggest a separate branch for one. If the user says "nightly", recommend every night instead.

The names the user gives are the tag names: `0.0.1` means the tag `0.0.1`, not `v0.0.1`. Follow the prefix of existing tags.

## Platforms

One matrix entry per platform and processor, in `build-release.yml`. CI tests on the same systems, in `ci.yml`.

| Platform | Runner | Usual files |
|---|---|---|
| Windows x64 / ARM64 | `windows-latest` / `windows-11-arm` | `.exe` or `.msi` installer, portable `.zip` |
| macOS ARM64 / x64 | `macos-latest` / `macos-15-intel`, or one universal build | `.dmg`, `.zip` |
| Linux x64 / ARM64 | `ubuntu-latest` / `ubuntu-24.04-arm` | `.AppImage`, `.deb`, `.rpm`, `.tar.gz` |
| Android | `ubuntu-latest` | `.apk` for GitHub, `.aab` for Play |
| iOS | `macos-latest` | `.ipa` through TestFlight or the store. GitHub users cannot install it |
| Web | `ubuntu-latest` | `.zip`, plus a deploy job |
| Docker | `ubuntu-latest` | push to `ghcr.io` in its own job with `packages: write`, no file in `dist/` |

- Labels change. Check them in the `actions/runner-images` README, and do not use a label `actionlint` or that README does not know.
- Linux binaries need the glibc of the build system or newer. Build on the oldest Ubuntu runner still offered if old distributions matter.
- Put platform and processor in each file name: `app-0.0.2-windows-x64.exe`. Users choose by name, and equal names overwrite each other.
- If a step differs by platform, add a matrix field or `if: runner.os == 'Windows'`. Give a platform its own job only when little is shared, as with Android and iOS.
- One failing platform stops the whole release. That is intended: a release with a missing platform confuses users and update checks.
- List the download for each platform in the README.

## Naming

- **Stable**: `x.x.y`, starting at `0.0.1`. Each release raises `y`. A manual run can raise minor or major instead.
- **Prerelease**: `x.x.x-beta.N` or `x.x.x-nightly.N`. `x.x.x` is the *next* stable version, because `0.0.2-beta.1` sorts before `0.0.2`. `N` restarts at 1 for each version.
- Write `-beta.1`, not `-beta 1` (tags cannot contain spaces) or `-beta1` (`beta10` would sort before `beta2`).

`release.py` works all this out from the git tags, so no workflow has to commit a version bump to a protected branch.

## Release notes

- **Stable** lists the PRs merged since the last **stable** release. Prereleases in between are ignored, so stable users see everything that is new for them.
- **Prerelease** lists the PRs merged since the last **prerelease** of that channel. The first one counts from the last stable.
- With no PRs in the range, it lists the commits, so projects that push directly do not get empty notes.

Do not swap this for `gh release create --generate-notes` alone. GitHub then picks the starting tag itself, which can be a prerelease, and a first stable release would lose most of its notes.

## Install the files

From this skill's folder into the target repo:

| From | To |
|---|---|
| `scripts/release.py` | `.github/scripts/release.py` |
| `assets/workflows/ci.yml` | `.github/workflows/ci.yml` (or add `workflow_call:` to the existing CI) |
| `assets/workflows/build-release.yml` | `.github/workflows/build-release.yml` |
| `assets/workflows/release.yml` | `.github/workflows/release.yml` |
| `assets/workflows/prerelease.yml` | `.github/workflows/prerelease.yml` |

Then:

1. In `release.py` set `PREFIX`, `SCHEME` and `MAIN`. If the app already shipped, say, 1.4.0 without a tag, set `BASE = (1, 4, 0)`, or it would start at 0.0.1. Existing prerelease tags of another shape need a change to `parse`.
2. In the trigger files enable the chosen triggers and delete the commented ones. Keep `workflow_dispatch` in `prerelease.yml` in every case. Set the branch name. Set `channel` in `prerelease.yml`. A channel other than beta or nightly must be added to `choices` in `release.py`.
3. In `build-release.yml` replace the failing `TODO` step with setup, version stamp and build. Fill the matrix with the platforms chosen, and do the same in `ci.yml`. A project that ships no files drops the `build` job and the download step, uses `needs: [plan, ci]` in `publish`, and drops `"${files[@]}"`.
4. If the user did not choose CI, remove the `ci` job, set `needs: plan` and `if: needs.plan.outputs.skip != 'true'` on `build`, and run the tests as a step there. Broken code must not be released either way.
5. Check that the action versions are current: `gh api repos/actions/checkout/releases/latest --jq .tag_name`.
6. Run `python3 .github/scripts/release.py plan --channel stable` locally and compare with the user's answers.

If the repo already has release workflows, change those instead of adding a second set.

Before the first release, check the permanent app id (`appId`, `applicationId`, bundle id). Changing it later breaks updates, so a placeholder must go now. electron-builder also needs a maintainer name and email for `.deb`, which become public.

## Stamp the version

The tag is the source of truth, so the build writes `$VERSION` into the manifest before building:

| Stack | Command or note |
|---|---|
| npm, Electron | `npm version "$VERSION" --no-git-tag-version --allow-same-version` |
| Tauri | the `version` in `tauri.conf.json`, or `package.json` if it points there |
| Rust | `cargo set-version "$VERSION"` (cargo-edit) |
| Python | PEP 440 has no nightly: `v=${VERSION/-beta./b}; v=${v/-nightly./.dev}`, then write `$v` into `pyproject.toml` |
| Go | `-ldflags "-X main.version=$VERSION"` |
| .NET | `-p:Version=$VERSION` |
| Android, Flutter | `versionName` takes `$VERSION`. `versionCode` must be an integer that always rises: `github.run_number` differs per workflow, so use the commit count |
| iOS, macOS, MSI | numeric only: use the part before `-`, and a rising build number |

## Pitfalls

| Problem | Cause and fix |
|---|---|
| Another workflow on `release: published` never starts | Releases made with `GITHUB_TOKEN` do not trigger workflows. Publish to npm, PyPI or stores from a job in `build-release.yml` |
| "Resource not accessible by integration" | The calling workflow must grant `contents: write` itself. An organization policy can still block it |
| Version starts again at 0.0.1 | Checkout without `fetch-depth: 0`, a wrong `PREFIX`, or local tags never pushed. Tell the user to run `git push origin --tags` first |
| Notes of a release branch show no PRs | `main` was squashed or rebased into the release branch, which changes the commit ids. Fast-forward it or use a merge commit |
| Merging the new workflow publishes at once | Expected with a push trigger. Warn the user before they merge |
| Fast pushes give fewer prereleases than pushes | GitHub keeps one waiting run per concurrency group. The next prerelease includes the skipped changes. `queue: max` keeps them all |
| Manual button missing | `workflow_dispatch` shows up only once the file is on the default branch |
| Upload fails on duplicate names | Matrix builds produced equal file names. Add OS and architecture |
| Hotfix while 0.1.0-beta.1 exists becomes 0.1.0 | By design the next stable is the pending version. For a real 0.0.x hotfix, create that release by hand |
| Stable on push cannot raise minor or major | Run the prerelease by hand with that bump first. The next stable takes over its version |
| Install warnings on Windows or macOS | Unsigned builds. See [signing.md](signing.md) |

Pass inputs and PR titles to shell steps through `env` or files, as the templates do. Writing `${{ ... }}` with such text inside `run:` lets a PR title execute code.
