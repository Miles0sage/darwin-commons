# Darwin Commons Schema

Each line of `fingerprints.jsonl` is a JSON object:

```json
{
  "fingerprint": "0b8ed4dc613c4688",
  "error_class": "KeyError",
  "normalized_signature": "File \"a.py\", line N, in mod\\n...",
  "transformer_path": "transformers/0b8ed4dc613c4688.py",
  "transformer_sha256": "abc123...",
  "generator": {
    "model": "gemini-flash-latest",
    "provider": "google",
    "timestamp": "2026-04-24T03:12:44Z"
  },
  "provenance": {
    "contributor_hash": "ch-a1b2c3d4",
    "public_heal_id": "ph-2026-04-24-000042",
    "attestation_phrase_sha256": "hash-of-the-attestation-string-they-submitted"
  },
  "license": "CC-BY-SA-4.0"
}
```

Quarantined entries (`quarantine.jsonl`) add:

```json
{
  "quarantine": {"reason": "transformer did not parse", "first_seen": "...", "retries": 0, "last_error": "..."}
}
```

## Protocol status
This schema IS the de-facto protocol. When Darwin Commons reaches 500 entries, we will formalize as an OpenAPI spec. Until then: the endpoint's JSON is the spec.
