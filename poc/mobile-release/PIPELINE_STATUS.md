# Pipeline verification notes

- GitHub Actions package/build/ZIP integrity/SHA-256 stage is validated by the first successful run.
- AtomGit Release publishing is gated behind a manual workflow dispatch input and the repository secret ATOMGIT_TOKEN.
- AtomGit API authentication uses the documented access_token query parameter.
- Release creation sends JSON in the POST body; upload URL requests use GET query parameters.
- Public attachment download is intended to be anonymous. The Android client must verify SHA-256 before install.
- A real AtomGit upload/download and mainland carrier-network test remains pending until the owner adds ATOMGIT_TOKEN and runs the publish job.
