# Generated health artifacts

This directory is reserved for local, regenerable health reports. Do not place credentials, API keys, private keys, or raw sensitive payloads here.

- `privacy-scan.json` is a **local diagnostic only**. It contains file paths, line numbers, and finding kinds, not matched values. Do not publish or commit it.
- `vault-health.json` is a redacted structural summary when generated.
- These reports are not canonical memory and should not be loaded into normal vault retrieval.
- The current scan found 182 key-shaped strings across pre-existing fixtures, archived notes, and documentation. It found no adapter-script secrets. Do not delete or rewrite those files as part of this integration; review them separately.

The report files are ignored by git via the vault `.gitignore`.
