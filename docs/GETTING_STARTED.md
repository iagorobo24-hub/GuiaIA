# Getting started with GuiaIA

[English README](../README.md) · [README en español](../README.es.md) · [Capability status](FEATURE_STATUS.md)

Choose the smallest route that answers your question. The public source is a developer preview; do not treat an isolated QA report as production or multiplayer acceptance.

## 1. Offline demo (recommended first)

Requirements: Git and Python **3.11+**. Nothing else is needed for this route.

```sh
git clone https://github.com/iagorobo24-hub/GuiaIA.git
cd GuiaIA
python -I -B examples/offline_demo.py
```

This works without package installation on Windows, Linux and macOS with the corresponding Python launcher. It calls the actual MCP handler using memory streams, reads the shipped synthetic JSON fixture, and verifies that a plan is not executed and a rejected request performs no action. The script prints JSON and fails with a non-zero exit if its no-execution contract is violated. No server, credential, port, account or game directory is used. It is labelled `PASS SIMULADO`.

Expected: `protocol: 2025-11-25`, five tools, `metrics_live: false`, `production_changes: 0`, `executed: false`, `unsupported_command_denied: true`. The report is deterministic; it is not a benchmark of any real world.

## 2. Read-only MCP integration and Python tests

Install into a project-local virtual environment if you want to connect an MCP client or run regression tests:

```sh
python -m venv .venv
# POSIX: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install .
python -m unittest discover -s tests -v
```

The Python package has no runtime dependencies outside the standard library; package installation can need build dependencies. For a build-free local test, set `PYTHONPATH` to `src` (PowerShell `$env:PYTHONPATH = "src"`; POSIX `PYTHONPATH=src`) then run `python -B -m unittest discover -s tests -v`.

Follow [MCP configuration](MCP_USAGE.md) to start the local stdio gateway from your client. Start with the synthetic JSON rather than a real server. Simulator tests and all status reports distinguish actual/live values from unavailable data.

## 3. Companion development (Node, no game required for ordinary tests)

The companion package declares **Node.js 22+**. Use a supported Node version, a checkout of this repository, and the pinned npm lockfile. No globally installed modules are required.

```sh
cd companion
npm ci --ignore-scripts --no-audit --no-fund
npm test
```

`npm ci` can require downloads from the configured npm registry on first use; `--ignore-scripts` matches the companion CI. Do not equate these Node tests with a real Minecraft session. Any hardware-dependent tests that are skipped need explicit separate acceptance. The runner reports the current local counts.

To inspect the CLI's actual options, after installing dependencies run `node src/cli_v1.js --help`. This does not connect to a server. The interactive CLI uses an opt-in `--dashboard` (default loopback port 8080), not a public HTTP service. Never expose the dashboard or use an untrusted public server.

See the [companion README](../companion/README.md) for historical laboratory progress and [V1.1 user manual](V1_1_USER_MANUAL.md) for option reference. Their game launch examples are not the first-run offline route.

### Separate clean-checkout acceptance (optional local QA)

From a **clean** repository root, `python scripts/qa_clean_checkout.py` exports tracked files from HEAD into a new temporary directory, installs cached npm dependencies with network and dependency scripts disabled, runs the test suites, and checks a QA-owner launch guard. Requires an already complete npm cache, Node 22+, Python 3.11+ and Git. A new-machine npm cache can be incomplete. See the [historical run](QA_CLEAN_CHECKOUT_2026-11-02.md): a separate local checkout is not an independent-machine beta.

### Synthetic diagnostic sandbox

With the local Python package available (or `PYTHONPATH=src`), `python scripts/qa_diagnostic_sandbox.py --mock` runs two synthetic snapshots through the diagnostic comparison. It is not game or physics evidence.

## 4. Real Minecraft and Fabric (advanced, explicitly separate)

Only after reviewing the [security policy](../SECURITY.md), [capability status](FEATURE_STATUS.md) and relevant licenses, use an authorized, disposable isolated server with Java 21 and the version-matched Minecraft Java 1.21.1/Fabric/Cobblemon components required by that specific test. Do not use any existing world, personal server, public multiplayer server, private keys or player accounts for a routine development check.

The repository includes historical isolated runners for diagnostics, observer/identity bridge, signed delivery and V1.1 game missions. Before using any runner, read its argument parsing and prerequisites; some provision external Java/game/mod artifacts or bind ports and start processes. Review [Fabric observer setup](../fabric-observer/README.md), [observer and diagnostics](WORLD_OBSERVER.md), [signed delivery evidence](VERIFIED_CAPABILITIES.md) and the [V1.1 historical audit](V1_1_TECHNICAL_AUDIT_REPORT.md). A local `--mock` result is not a substitute for these separate tests.

For authenticated real operator actions, explicitly arrange identity enrollment, the applicable authorization and witness boundary, and safe isolated recovery before invoking any game-changing action. Do not assume offline usernames establish identity. Stop and review failures, interrupted mutations or unavailable dependencies; do not bypass the guardrails.

## 5. Where next?

- [MCP usage](MCP_USAGE.md) for synthetic/local read-only tools.
- [Architecture](ARCHITECTURE.md) and [schemas](../schemas/v1/) for implementation details.
- [Capability status](FEATURE_STATUS.md) and [historical evidence](VERIFIED_CAPABILITIES.md) for what has and has not been demonstrated.
- [Contributing](../CONTRIBUTING.md) to report a problem or improve the project with a scoped reproducible test.
