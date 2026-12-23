# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-23

### Added
- Options: repository, website, developer and bug report links, privacy, theming, app icon, errors and screens, data export/import/clear, permissions handling, in-app statistics, executable signing
- Question about the platforms the workflows build for, with a build matrix and runner table

### Changed
- Checkboxes are now three calls, grouped by what people see, what the app does, and automation
- "Privacy policy" became "Privacy", which includes a page in the app
- Works in any agent harness, not only Claude Code: tool-neutral question wording, no Claude-only tool allowlist, and install steps for the shared `~/.agents/skills/` folder

### Lesson Learned
Signing touches secrets and can fail silently, so the user adds every key themselves and a stable release stops when one is missing.

## [1.0.0] - 2026-12-23

### Added
- Checkbox selection of app pages, credits, features, project files and automation
- Choice of scheme: commit per feature, PR per feature, one PR, or uncommitted
- Release and prerelease workflow templates sharing one build
- `release.py`: versions from git tags, notes from merged PRs

### Lesson Learned
GitHub's automatic release notes choose their own starting tag, which can be a prerelease. The skill selects the range itself so that a stable release lists everything since the last stable one.
