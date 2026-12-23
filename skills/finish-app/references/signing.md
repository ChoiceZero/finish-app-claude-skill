# Executable signing

Signing proves who built a file and that nobody changed it. Without it, Windows SmartScreen and macOS Gatekeeper warn users or block the app, and Android refuses to install.

Contents: [Ask](#ask) · [Options](#options) · [Secrets](#secrets) · [In the workflow](#in-the-workflow) · [Verify](#verify)

## Ask

For each chosen platform, ask what the user already has. Say what it costs before they choose: some options need a paid account, an identity check and days of waiting. Prices and rules change, so check the provider first: [Azure](https://learn.microsoft.com/azure/artifact-signing/), [SignPath](https://signpath.org/), [Apple](https://developer.apple.com/programs/). "Prepare it, I will add the certificate later" is a valid answer.

## Options

| Platform | Options |
|---|---|
| Windows | **Azure Artifact Signing** (formerly Trusted Signing): cloud, monthly fee. Public certificates only for organizations in listed countries and for individuals in the US and Canada, so check eligibility first. **SignPath Foundation**: free for open source projects that already have a release. It appears as publisher, each release needs manual approval (impractical for nightlies), and the site must carry its signing policy. **Certificate from a CA**: the key must stay in a hardware token or cloud HSM, so there is no `.pfx` to upload. Use the CA's cloud signing tool |
| macOS | **Developer ID** certificate plus notarization. Needs the paid Apple Developer Program |
| iOS | Distribution certificate and provisioning profile, same program |
| Android | Own keystore. With Play App Signing Google holds the app key, and a lost upload key can be reset. Without it, a lost key means no more updates to that app, ever |
| Linux, and any file | **GitHub artifact attestation** (`actions/attest`): free for public repos, no key to manage. Users check with `gh attestation verify <file> --repo <owner>/<repo>`. GPG for `.deb` and `.rpm` repositories |

An attestation shows where a file was built. It does not remove Windows or macOS warnings, so do not present it as a replacement. A self-signed certificate does not remove them either.

New Windows certificates can still show SmartScreen warnings until the app has gained reputation. Tell the user.

Updater signatures (Tauri, Sparkle) are separate keys and are needed as well. Losing one cuts off every installed copy from updates.

## Secrets

Only the user handles certificates and passwords. Never ask for them in the chat, never read them, and never write them into the repo.

- Give the user the exact commands: `gh secret set MACOS_CERTIFICATE < cert.b64` for files, `gh secret set MACOS_CERTIFICATE_PASSWORD` (it prompts) for text.
- Creating a key, such as an Android keystore, is the user's step too. Tell them to back it up in two places before the first release.
- Add `*.p12`, `*.pfx`, `*.jks`, `*.keystore` and `*.p8` to `.gitignore`.
- Prefer OIDC login (Azure) over stored client secrets.
- Best in a GitHub environment named `release`, limited to the release branches, with a reviewer if they want a manual gate.
- Never expose them to `pull_request` runs. In particular, no signing in `ci.yml`.

| Platform | Secrets |
|---|---|
| macOS | certificate (`.p12`, base64), its password, App Store Connect API key (`.p8`), key id, issuer id |
| Windows with Azure | client id, tenant id, subscription id (OIDC, no secret value) |
| Android | keystore (base64), store password, key alias, key password |

## In the workflow

Sign in the `build` job of `build-release.yml`, after building and before `upload-artifact`.

1. **Use the build tool's own support first.** electron-builder, Electron Forge, Tauri, Gradle, Xcode and Flutter sign and notarize when their variables are set. Read their current docs for the names. Hand-written `codesign` or `signtool` steps are for tools without support.
2. **Pass secrets on.** `build-release.yml` is a reusable workflow and sees no secrets by default. Add `secrets: inherit` to the job in `release.yml` and `prerelease.yml`, and `environment: release` to `build` if an environment is used.
3. **Pass permissions on.** OIDC and attestations need `id-token: write`, attestations also `attestations: write` and `artifact-metadata: write`. Grant them in the calling workflow and in the job.
4. **Order.** Sign the inner binaries, then build and sign the installer, then notarize and staple (macOS), then make updater signatures, checksums and attestations. Any later change to a file breaks its signature.
5. **Limit it to the platform**: `if: runner.os == 'Windows'`. The Azure action runs only on Windows x64 runners.
6. **Timestamp** Windows signatures, or they expire together with the certificate.
7. **Clean up**: write keys to `$RUNNER_TEMP`, use a temporary keychain, and delete both in an `if: always()` step.
8. **Missing secrets.** A stable release must fail with a clear message, never ship unsigned in silence. If the user has no certificate yet, leave signing out of the running workflow, list the missing steps in the report, and explain in the README how to open the unsigned app.

macOS apps need the hardened runtime (`codesign --options runtime`) for notarization, with the smallest set of entitlements. Forgetting one usually shows up as a crash only in the signed build, so start that build once.

## Verify

Check in the workflow right after signing, so that an unsigned file cannot be published:

| Platform | Command |
|---|---|
| Windows | `signtool verify /pa /v app.exe` |
| macOS | `codesign --verify --deep --strict --verbose=2 App.app`, `spctl --assess --type execute -vv App.app`, `xcrun stapler validate App.dmg` |
| Android | `apksigner verify --print-certs app.apk` |
| Attestation | `gh attestation verify <file> --repo <owner>/<repo>` |

Then the user downloads the first signed prerelease on a clean machine and opens it. Local copies skip the checks that downloaded files get.
