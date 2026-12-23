# Building each feature

Read only the sections for chosen features.

Contents: [About](#about-page) · [Legal and licenses](#legal-and-open-source-licenses) · [LICENSE](#license) · [Developers and development line](#developers-and-development-line) · [Links and bug reports](#links-and-bug-reports) · [Support links](#support-links) · [Setup](#setup-page) · [Help](#help-page) · [Tutorials](#tutorials) · [Languages](#languages) · [Theming](#theming) · [App icon](#app-icon) · [Errors and screens](#errors-and-screens) · [Export, import and clear data](#export-import-and-clear-data) · [Permissions](#permissions-handling) · [Statistics](#in-app-statistics) · [Updates](#check-for-updates) · [Changelog](#changelog) · [README](#readme) · [Marketing site](#marketing-site) · [Community files](#community-files) · [CI and Dependabot](#ci-and-dependabot) · [Privacy](#privacy)

## About page

Show app icon, name, one-line description, version, and links to source, license, changelog and issue tracker. Add the chosen credits: developers, support links, development line, open source licenses.

- Read the version from the build (`app.getVersion()`, `import.meta.env`, `importlib.metadata`, `env!("CARGO_PKG_VERSION")`, `PackageInfo`). Local builds may show `dev`.
- Make the version easy to copy: people paste it into bug reports.

## Legal and open source licenses

One page (or a section of About) with the app's own license, the third-party licenses, and links to the privacy policy or terms if they exist.

Generate the third-party list during the build, with full license texts. Many licenses, MIT and BSD included, require shipping the text and copyright line, so a list of names does not comply.

| Stack | Generator |
|---|---|
| npm | `generate-license-file` or `rollup-plugin-license`. With a handful of dependencies, a few lines in the build config that read each `LICENSE` file are enough |
| Rust | `cargo-about` |
| Python | `pip-licenses --with-license-file` |
| Go | `go-licenses save` |
| Flutter | built in: `showLicensePage` |
| Android | AboutLibraries |
| iOS | LicensePlist |
| .NET | `nuget-license` |

Cover shipped dependencies, not dev-only ones. Add bundled fonts, icons and sounds by hand: generators miss them. If a dependency's license conflicts with the app's (GPL code in an MIT or closed app), tell the user. It is their decision, and this is not legal advice.

## LICENSE

Fetch the exact text: `gh api licenses/mit --jq .body` (list keys with `gh api licenses --jq '.[].key'`). In MIT and BSD fill `[year]` and `[fullname]`. In Apache-2.0 and GPL leave the text untouched, including the appendix. Set the manifest's license field to the SPDX id (GPL needs `-only` or `-or-later`).

An existing LICENSE stays. Changing it needs the agreement of every contributor, so raise that instead of doing it.

## Developers and development line

Names, roles and links from the user, in the shared app info. For many contributors, link to the repo's contributors page.

Development line: use the exact wording chosen, as one translatable string with the place as a variable. In "Made with ❤️ in X", give the heart a text alternative ("love") so screen readers read the sentence. Usual spot: the bottom of About, the site footer and the README end.

## Support links

| Service | Link | `.github/FUNDING.yml` key | Simple Icons slug |
|---|---|---|---|
| GitHub Sponsors | `https://github.com/sponsors/<name>` | `github` | `githubsponsors` |
| Buy Me a Coffee | `https://buymeacoffee.com/<name>` | `buy_me_a_coffee` | `buymeacoffee` |
| Patreon | `https://www.patreon.com/<name>` | `patreon` | `patreon` |
| Ko-fi | `https://ko-fi.com/<name>` | `ko_fi` | `kofi` |
| Liberapay | `https://liberapay.com/<name>` | `liberapay` | `liberapay` |
| Open Collective | `https://opencollective.com/<name>` | `open_collective` | `opencollective` |
| PayPal or other | full URL from the user | `custom: ["<url>"]` | `paypal` |

- Put them in three places: the app (About or the chosen place), `FUNDING.yml` (gives the repo a Sponsor button), and the README.
- Logos: download `https://cdn.jsdelivr.net/npm/simple-icons/icons/<slug>.svg` into the project's assets. Do not hotlink from the app: that leaks user IPs and breaks offline. Logos are trademarks, so keep the shape and always show the service name next to them.
- README badge: `https://img.shields.io/badge/<Label>-<hex>?logo=<slug>&logoColor=white`.
- Open links in the system browser in desktop and mobile apps.
- iOS and Android stores restrict outside payment links. If the app ships there, warn the user and check the current store rules first.

## Links and bug reports

Repository, website and developer links live in the shared app info and show in About, unless the user chose another place. If About was not chosen, put them in settings, the help menu or the footer. Open them in the system browser in desktop and mobile apps. A private repo gets no link: users would see a 404.

**Report a bug** opens a prefilled report that the user reviews and sends. It never sends by itself.

- GitHub: `https://github.com/<owner>/<repo>/issues/new?labels=bug&body=<encoded>`. With an issue form, use `?template=bug.yml&<field id>=<value>` instead, since `body` is ignored there.
- Fill in version, OS and the kind and place of the last error. Leave out user content, file paths, names and tokens, because issues are public. Raw messages can contain them: `JSON.parse` errors quote the data, file errors show the path.
- Users without a GitHub account need a second way, such as an email address, if the user gave one.
- Place it on the error screen too, where bugs are met.

## Setup page

Shown once, on first run. Ask only for what the app needs to work (language, folder, account, permissions), each with a working default. Allow skipping, save when finished, and make it reachable again from settings. Existing users must not see it after an update: treat existing settings as already set up.

## Help page

Read the code for what users can do and what goes wrong, then write short answers: common tasks, keyboard shortcuts, error fixes, where data is stored, how to report a bug (link to a new issue with version and OS filled in). Keep it available offline.

## Tutorials

Task-based: "Create your first X", with numbered steps and the visible result of each. Two or three good ones beat ten thin ones. Follow each in the app, or in the code if it cannot run, before you write it down. Put them in the app, `docs/`, or on the site, wherever the user chose. Use an in-app tour only if the UI toolkit has one or the user asks.

## Languages

Use the existing i18n setup, else the framework's standard one (Flutter `gen-l10n`, Android/iOS string resources, `i18next`, `gettext`, `fluent`). A hand-made key/value lookup is enough only for tiny apps, since plurals need real support.

- Move all visible strings, including errors, dates and numbers. A half-translated screen looks broken.
- Default to the system language, let the user override it, and fall back to the source language.
- List languages by their own names (Español, Deutsch, 日本語).
- Right-to-left languages need a layout check.
- Add a test that all files have the same keys and placeholders.
- Tell the user that machine translations need a native reader. CONTRIBUTING should explain how to add or fix a language.

## Theming

Light, dark and "follow the system" as default, saved, with a switch in settings.

- First move hard-coded colors into the project's token system (CSS variables, theme object, resource dictionary). A theme on top of scattered hex values leaves unreadable corners.
- Name tokens by role (`surface`, `text`, `accent`), not by color.
- Apply the saved theme before the first paint, or dark users get a white flash.
- Cover the parts that are easy to forget: native controls (`color-scheme`), scrollbars, title bar, status bar, charts, code blocks, logos, focus rings.
- Check contrast in every theme: 4.5:1 for text, 3:1 for controls.

## App icon

Use the user's artwork if there is any. Otherwise draw one simple SVG: one shape that stands for what the app does, in the app's colors, readable at 16 px, without small text. Show it to the user as a proposal.

Keep one master (SVG or 1024 px PNG) and generate the rest with the platform's tool, so a new icon is one command:

| Target | Files | Tool |
|---|---|---|
| Web | `favicon.svg`, `favicon.ico`, 180 px `apple-touch-icon`, 192, 512 and maskable 512 px in the manifest | ImageMagick, `sharp` |
| Tauri | full set | `tauri icon` |
| Electron | 1024 px PNG | `electron-builder` converts it |
| Windows, macOS, Linux | `.ico` (16 to 256 px), `.icns`, PNG and SVG in `hicolor` | ImageMagick, `iconutil` |
| Android | adaptive icon: foreground, background, monochrome | Android Studio Image Asset |
| iOS | 1024 px, no transparency | asset catalog |
| Flutter | full set | `flutter_launcher_icons` |

Look at the result at small size and on light and dark backgrounds. Replace the framework's default icon everywhere, including installer and tray.

## Errors and screens

Data features may already show damaged-data errors. Reuse those. List every screen, and give each one the states it can really have: loading, empty, error, offline, no results, not found, no permission. Build one shared component for them.

- Say what happened, what it means for the user's data, and what to do next, with a button (retry, go back, report a bug). No bare codes or stack traces. Details can sit behind a "Details" toggle that copies.
- Empty screens say what belongs there and offer the first action.
- Add a last-resort handler (error boundary, `window.onerror`, `unhandledrejection`, `FlutterError.onError`, `sys.excepthook`), so a crash shows a screen and not a blank window. It must still log the error.
- Never swallow an error to make it look clean, and never lose typed input when a save fails.
- Show loading only after about 300 ms, to avoid flicker. Announce errors to screen readers (`role="alert"`).
- Trigger each state on purpose once: cut the network, corrupt a file, open a wrong route.

## Export, import and clear data

First list everything the app stores and where: files, database, `localStorage`, caches, keychain.

- **Export**: one file in an open format (JSON, or CSV for tables) with `app`, `formatVersion` and `exportedAt`. Leave out passwords and tokens, and tell the user so.
- **Import**: treat the file as untrusted. Check size, format, version and every field before touching anything. Then ask: merge or replace. Apply all of it or nothing (transaction, or write to a temporary file and rename), and keep the old data until it succeeded. Refuse a newer `formatVersion` with a clear message. If the app renders imported text as HTML or Markdown, sanitize it at display, or a shared file can run code.
- **Clear**: say exactly what is deleted and what stays, offer an export first, and require a deliberate confirmation. Separate "clear cache" from "delete my data". Then return to the first-run state.
- Test the round trip: export, clear, import, compare. Also test a broken file and a file from an older version.

## Permissions handling

List the permissions the app declares and uses. Remove unused ones: stores reject them and users distrust them. If the app needs none, say that on the privacy page and add nothing. Do not invent a permission to have something to handle.

- Ask at the moment the feature is used, after one sentence on why. Not at startup.
- Handle all outcomes: granted, denied, denied for good (explain, and link to the system settings), restricted by a policy, and revoked while the app runs.
- The rest of the app keeps working after a denial.
- Check the state each time instead of saving it. Users change it outside the app.
- Prefer ways that need no permission: photo picker, system file dialog, share sheet.
- Declare the reason: `Info.plist` usage strings (iOS and macOS crash without them), Android manifest, browser extension manifest, Tauri capabilities, `Permissions-Policy`.
- List the permissions and their purpose on the privacy page. A settings row with the current state helps too.

## In-app statistics

A page with numbers about the user's own activity, computed from data the app already has and kept on the device. This is not telemetry. If the user wants usage data sent to them, that is a different feature: opt-in, off by default, described on the privacy page, and only after they confirm it.

- Pick three to six numbers that answer a real question ("How much did I write this month?"). Skip counts nobody acts on.
- Compute from the stored data. Add new event logging only if a chosen number needs it, and then say that history starts now.
- Mind time zones and the local first day of the week, and format numbers for the language.
- Use a chart only for a trend or comparison, with a text alternative. Use the project's chart library, or plain SVG for one small chart.
- Design the empty state: a new user has no data. Clearing data clears statistics too.

## Check for updates

First check who updates the app. Stores, package managers and websites already do, so there a version link is enough. If the user wants a check for a website anyway, compare with the version the site itself serves, unless people host their own copy. If the stack has an updater with signature checks (electron-updater, Tauri updater, Sparkle), use it. Otherwise notify and link to the release page. Never download and run a file without verifying a signature.

- Stable: `GET https://api.github.com/repos/<owner>/<repo>/releases/latest` leaves out prereleases. For the prerelease channel, list `/releases` and take the highest version of that channel.
- Compare versions as numbers. As text, `0.0.10` sorts before `0.0.9`, and `0.0.2-beta.1` must be lower than `0.0.2`.
- Check at most once a day, plus a manual button. The API allows 60 requests per hour per IP without a token. Never ship a token.
- Fail silently in the background and visibly on the button. Provide a setting to turn it off.
- Private repos cannot use this. Say so.

## Changelog

Pick one source, so the two never disagree:

- With a release workflow: GitHub Releases is the source. The app's changelog page shows the releases (cached, with a link when offline) and `CHANGELOG.md`, if chosen, links there.
- Without one, or if the repo already keeps one: `CHANGELOG.md` in Keep a Changelog format is the source, bundled into the app. Fill it from real tags and merged PRs, not from guesses.

Release bodies are Markdown from outside the app. Render them with a sanitizing renderer.

## README

Order: name and logo, one sentence on what it does and for whom, screenshot, install, use, then configuration, build from source, contributing, support, license. Extend what exists and keep the author's voice.

- Run every command you write, or say which ones you could not run.
- Check that the package name in an install command is this project (`npm view`, PyPI page). The name may belong to someone else.
- Badges only for things that exist: CI, latest release, license. If CI runs only inside a release workflow, point the badge at that workflow.
- Use a real screenshot. If you cannot take one, tell the user rather than linking to a missing file.
- Cut generic claims ("blazingly fast", "powerful") unless measured.

## Marketing site

One static page is usually enough: what it does, a real screenshot, download buttons to `/releases/latest`, three or so real features, support links, footer with license and credits. Take colors, type and icon from the app. Use the `frontend-design` skill if installed.

Put it in `site/` as plain HTML and CSS unless the repo already has a site framework. For GitHub Pages add a workflow with `actions/upload-pages-artifact` and `actions/deploy-pages`. The user must set Pages to "GitHub Actions" in the settings. Add title, description, Open Graph image and favicon. No invented testimonials, user counts or logos.

## Community files

- **CONTRIBUTING.md**: real setup, test and lint commands, branch and commit style seen in the history, how to open a PR, how to translate. If release notes come from PR titles, say so: titles are read by users.
- **Code of conduct**: `gh api codes_of_conduct/contributor_covenant --jq .body > CODE_OF_CONDUCT.md`, then replace `[INSERT CONTACT METHOD]`. Do not type it from memory.
- **SECURITY.md**: supported versions and a private way to report (GitHub private vulnerability reporting, which the user must enable, or an email).
- **Issue and PR templates**: `.github/ISSUE_TEMPLATE/bug.yml` (version, OS, steps, expected), `feature.yml`, `.github/pull_request_template.md`. Short forms get filled in.

## CI and Dependabot

Start from `assets/workflows/ci.yml` and replace the failing `TODO` step with the project's own setup, cache, lint, test and build commands. Run them locally first. Test on every OS the app ships to. Do not hide failing checks with `continue-on-error`: report them.

Dependabot: `.github/dependabot.yml` with the project's ecosystem and `github-actions`, weekly, grouped, so it does not flood the release notes.

## Privacy

A short privacy page in the app. Keep the text in one file (`PRIVACY.md`) that the app displays, so both stay equal. Stores also need a public URL.

- Describe what the code does. Search for network calls, analytics, crash reporting, storage, permissions, third-party fonts and embeds. State what is stored where, what is sent to whom and why, how long it stays, and how to export or delete it.
- Include the update check (GitHub sees the IP address) and the prefilled bug report.
- If the app collects nothing, say so plainly. Check it in the network log first.
- Give every optional connection a switch. Anything not needed for the app to work starts off.
- Report surprising findings to the user instead of only documenting them, such as an SDK that phones home.
- Tell the user that it is a draft based on the code and not legal advice.
