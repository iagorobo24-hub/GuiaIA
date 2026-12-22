"""Deterministic public demo: no server, credentials, dependency install or game actions."""
from __future__ import annotations

import io
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
# Always exercise the checked-out source, even without an installed distribution.
sys.path.insert(0, str(ROOT / "src"))

from guiaia.mcp import MCP, serve
from guiaia.observer import SnapshotObserver


def main() -> None:
    server = MCP(SnapshotObserver(str(ROOT / "examples" / "synthetic_world.json")))
    messages = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-11-25"}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
    ]
    for request_id, (name, arguments) in enumerate([
        ("guia_status", {}), ("guia_performance", {}), ("guia_diagnose", {}),
        ("guia_plan_gather", {"message": "GuiaIA recoge 3 troncos de roble"}),
        ("guia_plan_gather", {"message": "GuiaIA recoge 99 troncos de roble"}),
    ], start=3):
        messages.append({"jsonrpc": "2.0", "id": request_id, "method": "tools/call",
                         "params": {"name": name, "arguments": arguments}})
    inp = io.StringIO("\n".join(json.dumps(msg) for msg in messages) + "\n")
    output = io.StringIO()
    serve(server, inp, output)
    responses = {msg["id"]: msg["result"] for msg in map(json.loads, output.getvalue().splitlines())}
    status, performance, diagnosis, proposal = [responses[i]["structuredContent"] for i in range(3, 7)]
    refused = responses[7]
    if (responses[1]["protocolVersion"] != "2025-11-25"
            or any(responses[i].get("isError", False) for i in range(3, 7))
            or status.get("read_only") is not True
            or performance.get("metrics_live") is not False
            or diagnosis.get("production_changes") != 0
            or proposal.get("executed") is not False
            or refused.get("isError") is not True
            or refused["structuredContent"].get("action_performed") is not False):
        raise RuntimeError("Offline demo failed its no-execution contract")
    print(json.dumps({
        "demo_scope": "synthetic_fixture_only",
        "classification": "PASS SIMULADO",
        "protocol": responses[1]["protocolVersion"],
        "tools": [tool["name"] for tool in responses[2]["tools"]],
        "status": status,
        "performance": performance,
        "diagnosis": diagnosis,
        "gather_proposal": proposal,
        "unsupported_command_denied": refused["isError"],
        "action_performed": False,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
