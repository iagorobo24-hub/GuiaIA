# Scope, capabilities and evidence

[English README](../README.md) · [README en español](../README.es.md) · [Getting started](GETTING_STARTED.md)

GuiaIA v1.1.0 is a **public source release / developer preview** ([release](https://github.com/iagorobo24-hub/GuiaIA/releases/tag/v1.1.0)), not a certified production service or a supported public multiplayer beta. The Python package and Node package retain their own versions in their manifests; the repository release tag is not an assertion that either package is a published registry distribution.

| Route / function | Evidence available | Limits |
| --- | --- | --- |
| Offline MCP example | Reproducible `python -B examples/offline_demo.py` | Synthetic telemetry, diagnosis heuristic, gather proposal only; no real actions |
| Local read-only MCP | [Protocol, policy and observation tests](../tests/); [usage](MCP_USAGE.md) | No raw RCON, shell or world writes; visibility is bounded; missing data is not guessed |
| Mineflayer follow, gather and chest transfer | Prior [physical follow](https://github.com/iagorobo24-hub/GuiaIA/actions/runs/40836717049) and [gather-to-chest](https://github.com/iagorobo24-hub/GuiaIA/actions/runs/40855197839) disposable Minecraft QA; [evidentiary catalog](VERIFIED_CAPABILITIES.md) | Exact QA scenarios, not arbitrary gameplay or general online identity assurance |
| Signed identity and recovery | [Laboratory report](SECURE_RUNTIME_LAB_2026-10-30.md), [physical witness report](QA_REAL_FABRIC_PHYSICAL_WITNESS_2026-11-02.md) | Hardware/external witness guarantees depend on the configured deployment. An offline nickname is not identity. Interrupted or uncertain actions require review |
| Crafting DAG, blueprints, Cobblemon, telemetry dashboard | [V1.1 audit](V1_1_TECHNICAL_AUDIT_REPORT.md), [manual](V1_1_USER_MANUAL.md), [Node tests](../companion/test/) | Documented historical observations and executable tests; not an independent certification of every configuration. Dashboard must remain local and is opt-in. No unrestricted server actions |
| Fabric world observer | [Module documentation](../fabric-observer/README.md), [world observer](WORLD_OBSERVER.md), [CI](https://github.com/iagorobo24-hub/GuiaIA/actions) | One configured already-loaded chunk, aggregate bounded telemetry, not whole-world vision |
| Public multiplayer deployment | [Publication safeguards](PUBLICATION_GATES.md), [security policy](../SECURITY.md) | Not claimed ready. Obtain authorization, verify identity, review policies/licensing and use isolated tests first |

## Evidence vocabulary

- `PASS SIMULADO`: synthetic fixtures or mocks; no claim that the game executed the action.
- `PASS REAL SISTEMA`: a real local process or persistence/network boundary under a specified test harness, not automatically game physics.
- `PASS REAL MINECRAFT`: a specific disposable real-game run with server-observed evidence, not a guarantee of other servers, versions or production worlds.
- Historical audit totals are snapshots of their stated runs, not today's suite count. Current CI and freshly executed runner output are the source of truth for the checked-out code.

## Stability and external acceptance

The current safe first experience is the offline example. The local companion and Minecraft lab paths require further independent testing before any broader release. The public-source release and the previous audit reports remain available; their original dates and evidence are preserved. No game launch, account setup, real-world multiplayer acceptance, physical witness or Cobblemon compatibility is implied by today's offline demo.
