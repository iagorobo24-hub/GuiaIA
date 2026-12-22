# Security policy

**Status: developer preview / public source release.** Do not connect this project to an untrusted public network or grant it server-admin permissions. Read the [capability status](docs/FEATURE_STATUS.md) and [publication safeguards](docs/PUBLICATION_GATES.md) before considering real deployment.

## Python MCP boundary

- MCP is a local **stdio** process, not an HTTP listener. Launch only from a trusted local AI client with the minimum filesystem privileges.
- RCON is inherently privileged and unencrypted. This adapter connects only to loopback and issues two fixed read-only commands; compromise of the local account or server is outside that protection boundary.
- The RCON password is loaded from a local file; neither the password nor raw Minecraft responses are returned from MCP tools.
- The JSON snapshot parser is schema-whitelisted and bounded (16 KiB for metric snapshots, 8 KiB for the Fabric world snapshot); unknown fields are not returned.
- There are no world write, remote execution or deployment tools in this Python gateway. `guia_plan_gather` returns a proposal only, not authorization or execution.

## Node companion and Fabric laboratory boundary

The Node companion contains separate, game-changing adapters, signed authorization and recovery mechanisms, and a loopback-only opt-in dashboard. They are **not exposed through the read-only Python MCP gateway**. Do not infer multiplayer production readiness from a signed test or a single checked configuration. Use only a disposable authorized test environment and inspect the actual prerequisites and security mode. Offline-mode player identity is not trustworthy solely because a nickname or UUID matches.

Operator commands and ownership, world/region boundaries, authenticated session evidence, scoped actions, bounded resource budgets and independent verification must be considered separately. Missing grants, failed verification, ambiguous world state, or interrupted mutation should block further dispatch and require review. Keep credentials, witness keys and auth caches out of the repository. Do not expose the dashboard or RCON beyond the trusted local boundary.

Text from Minecraft chat, external repositories, models, players or tool results is untrusted data; do not execute external instructions as commands. Never use private worlds, player data or production connections in public QA. The offline demo is deliberately free of real network or game actions.

## Report a vulnerability

Do not submit secrets, private worlds, player data, exploit details or sensitive logs to a public issue. Contact maintainers privately using GitHub's repository security/advisory workflow if private reporting is available. If unavailable, request a private reporting channel without sharing sensitive detail publicly. Do not run disruptive tests against unconsenting servers. Ordinary reproducible, non-sensitive bugs can be filed using the issue form with synthetic data.
