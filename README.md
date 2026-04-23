# Darwin Commons

The public, signed, CI-verified corpus of agent failure fingerprints -> LibCST transformers.

Every entry is a tuple: `(traceback_fingerprint, error_class, cached_transformer, contributor_hash, license)`. Contribute by running [Darwin](https://github.com/Miles0sage/darwin) and opting in to publish.

## Live status
<!-- COUNTER_START -->
**Fingerprints: 20**
<!-- COUNTER_END -->

## What this is
- A public, attributed dataset of agent failure -> patch pairs
- Licensed under [LICENSE](LICENSE) for unrestricted reuse (with attribution)
- GPG-signed commits from `darwin-commons-bot` (key: `gpg-pubkey.asc`)
- CI-verified: every entry replayed on fresh checkout, failing entries move to `quarantine.jsonl`

## What this is NOT
- NOT a place to dump private or proprietary code (use your own Darwin instance)
- NOT a replacement for Sentry/Datadog
- NOT a primitive moat - the corpus is the moat

## Schema
See [SCHEMA.md](SCHEMA.md).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). TL;DR: submit through Darwin's `/darwin/heal/public` with `publish_to_commons=true` and the contributor attestation phrase.

## Badges
Earn a contributor badge by submitting fingerprints. Claim your SVG at:
`https://<darwin-server>/darwin/commons/badge/<your-contributor-hash>`

## License
CC-BY-SA-4.0. See [LICENSE](LICENSE). Transformers and metadata are attribution-required.
