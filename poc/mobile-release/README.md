# Mobile release pipeline POC

This proof of concept validates the phone-first delivery path:

1. GitHub Actions packages a tiny web game as an MPK (ZIP) file.
2. The workflow validates the manifest and computes SHA-256.
3. The artifact is retained as a GitHub Actions artifact for inspection.
4. On a manually dispatched run with `publish_atomgit=true`, the workflow creates an AtomGit Release and uploads the MPK attachment.
5. The Android client can discover the latest public release and download the attachment anonymously.

## Required GitHub repository secret

Add `ATOMGIT_TOKEN` in **Settings → Secrets and variables → Actions**. Use a narrowly scoped AtomGit personal access token with permission to create releases and upload release assets to `Tsukumokawamomo/lb`.

Never put this token in source code, workflow inputs, or the Android app.

## Run

- A push to this POC branch runs package validation and uploads a GitHub Actions artifact.
- To test AtomGit publishing, open **Actions → Mobile Release POC → Run workflow**, set `publish_atomgit` to `true`, and run it after adding the secret.

The AtomGit publish step is deliberately manual so an ordinary code push cannot publish publicly by accident.

## MPK contract

An MPK is currently a ZIP archive containing:

- `manifest.json`
- `index.html`
- `assets/*`

This POC is a transport/build validation, not yet the Android host app. The client should verify the downloaded MPK SHA-256 against the release manifest before installing it.
