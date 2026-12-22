<div align="center">
  <img src="assets/guiaia-hero.svg" alt="GuiaIA — Your world. An AI by your side." width="100%">
  <h1>GuiaIA</h1>
  <p><strong>A Minecraft Java companion research project and safe, read-only MCP toolkit.</strong></p>
  <p><a href="README.es.md">Español</a> · <a href="docs/GETTING_STARTED.md">Get started</a> · <a href="docs/FEATURE_STATUS.md">Capability status</a> · <a href="docs/ARCHITECTURE.md">Architecture</a></p>
  <p>
    <a href="https://github.com/iagorobo24-hub/GuiaIA/releases/tag/v1.1.0"><img src="https://img.shields.io/github/v/release/iagorobo24-hub/GuiaIA?style=flat-square" alt="Public release"></a>
    <a href="https://github.com/iagorobo24-hub/GuiaIA/actions/workflows/ci.yml"><img src="https://github.com/iagorobo24-hub/GuiaIA/actions/workflows/ci.yml/badge.svg" alt="Python CI"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-55b6dc?style=flat-square" alt="MIT license"></a>
    <img src="https://img.shields.io/badge/Python-3.11%2B-blue?style=flat-square" alt="Python 3.11+">
    <img src="https://img.shields.io/badge/Node.js-22%2B-339933?style=flat-square" alt="Node.js 22+">
    <img src="https://img.shields.io/badge/status-developer%20preview-orange?style=flat-square" alt="Developer preview">
  </p>
</div>

## Start here: try GuiaIA without Minecraft

Clone the public source and run the offline example using Python 3.11 or newer. It requires no packages, Java, Node.js, Minecraft, account, API key or running server.

```sh
git clone https://github.com/iagorobo24-hub/GuiaIA.git
cd GuiaIA
python -B examples/offline_demo.py
```

The script exercises the real MCP message handler against a **synthetic** metric snapshot, using only in-memory streams. Expect JSON with:

| Observation | Expected result |
| --- | --- |
| MCP negotiation | `2025-11-25` and five registered tools |
| Synthetic performance | 61.5 MSPT / 16.2 TPS / 342 entities, `metrics_live: false` |
| Diagnosis | Heuristic findings, `production_changes: 0` |
| Gather proposal | Three oak logs, `mode: proposal_only`, `executed: false` |
| Unsupported quantity | Refused, `unsupported_command_denied: true` |

This is **PASS SIMULADO**, not a Minecraft gameplay recording. The example does not start a server, change a world or enact a plan.

## What the repository contains

| Component | Purpose | Scope |
| --- | --- | --- |
| [Python MCP gateway](src/guiaia/) | Local stdio tools for bounded, sanitized observation, diagnosis and deterministic Spanish gather proposals | Read-only or proposal-only; no raw commands or execution API |
| [Node companion](companion/) | Mineflayer-based movement, inventory/crafting/blueprint and Cobblemon research, typed actions, recovery journals and authorization | Isolated QA and developer preview; not a public multiplayer-ready bot |
| [Fabric observer](fabric-observer/) | Aggregate loaded-chunk telemetry and optional signed identity bridge | Minecraft Java 1.21.1; deployment and authentication require separate, authorized setup |
| [Schemas](schemas/v1/) and [tests](tests/) | Bounded data contracts and regression tests | See the current runner's output, not historical test counts |

The project tracks different forms of evidence instead of treating mocks as gameplay: simulated/unit tests, local system checks and prior disposable real-Minecraft laboratory runs. The [capability status](docs/FEATURE_STATUS.md) explains what each proves and what remains unverified. The public source release [v1.1.0](https://github.com/iagorobo24-hub/GuiaIA/releases/tag/v1.1.0) is not an independent production certification.

## Developer paths

- **Try the read-only toolkit:** [Getting started](docs/GETTING_STARTED.md) · [MCP configuration](docs/MCP_USAGE.md)
- **Inspect the companion:** [Node QA history](companion/README.md) · [V1.1 user manual](docs/V1_1_USER_MANUAL.md) (laboratory/reference only)
- **Understand the implementation:** [Architecture](docs/ARCHITECTURE.md) · [Verified capability reports](docs/VERIFIED_CAPABILITIES.md) · [Evolution](docs/PROJECT_EVOLUTION.md)
- **Contribute or review:** [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Roadmap](docs/ROADMAP.md) · [Historical audit](audit_report.md)

### Run tests without opening Minecraft

```sh
python -m venv .venv
# POSIX: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install .
python -m unittest discover -s tests -v
```

For Node tests, use Node 22+ and install pinned dependencies locally (the first installation may need network access):

```sh
cd companion
npm ci --ignore-scripts --no-audit --no-fund
npm test
```

The real Minecraft QA runners are a separate, opt-in route. They require a disposable authorized environment, compatible Java/mods and a review of the applicable game/mod licenses and requirements. Do not start them against personal, shared or production worlds. See [getting started](docs/GETTING_STARTED.md) for the distinction.

## License

The project source is released under the [MIT License](LICENSE). Minecraft and Cobblemon are independent projects; their relevant licenses and requirements are not replaced by this repository's license. GuiaIA is not affiliated with Mojang or Microsoft.
