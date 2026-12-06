# Initial threat model — design review checklist, not an audit

Assets: original target bytes, project annotations, analysis evidence, credentials, license signing keys, release artifacts.

Trust boundaries: imported files and archives; parser workers; local engine/MCP processes; optional AI endpoints; plugins; database; packaging and CI.

| Risk | Required control | Verification |
| --- | --- | --- |
| Malformed binary / archive | Bounded parsing, isolated workers, no automatic execution | Truncation, size, timeout and malformed-input tests |
| Archive traversal | Reject absolute paths, traversal and unsafe links before extraction | Synthetic malicious-path fixtures |
| Command injection | Structured arguments, trusted executables, no shell interpolation | Subprocess boundary tests |
| Data disclosure | Local default, explicit transfer consent, credential redaction | Negative network and log tests |
| Prompt injection | Treat extracted strings and tool responses as data | Untrusted-content regression tests |
| Supply chain | Reviewed dependencies, immutable CI pins, SBOM | Dependency and license audit |
| License compromise | Public verification keys only in client | Signature and artifact review |
| Corrupt projects | Transactional storage and recovery | Interrupted-write and migration tests |

Legacy caveat: native parsers and objdump are not fully sandboxed; use isolation for unknown targets. The new product must demonstrate controls through tests before release.
