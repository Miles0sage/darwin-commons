# Contributing to Darwin Commons

## Via Darwin public endpoint
POST to `https://<darwin-server>/darwin/heal/public` with:

```json
{
  "stderr": "<full Python traceback>",
  "source_code": "<full failing source>",
  "publish_to_commons": true,
  "contributor_attestation": "I have the right to submit this code under CC-BY-SA-4.0."
}
```

Your contribution writes to `fingerprints.jsonl` on the next 15-minute sync tick.

## Via pull request (manual)
Fork this repo, add a JSONL entry + transformer file, open PR. Each PR must:
- Include a valid `contributor_attestation` for each entry
- Pass `commons-verify.yml` CI (replays the transformer)
- Be GPG-signed

## Code of Conduct
See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
