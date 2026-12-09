#!/usr/bin/env python3
"""Replay a synthetic proposal/approval/write lifecycle without network calls."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, replace
from pathlib import Path
from typing import Any

from agent_field_guide.delivery import Approval, Dispatcher, Proposal, Snapshot
from agent_field_guide.io import stable_json


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    snapshot = Snapshot(
        tenant=data["tenant"],
        account=data["account"],
        version=data["snapshot_version"],
        policy_version=data["policy_version"],
        currency="EUR",
        refundable_cents=data["refundable_cents"],
        evidence_ids=tuple(data["evidence_ids"]),
    )
    proposal = Proposal(
        tenant=snapshot.tenant,
        account=snapshot.account,
        snapshot_version=snapshot.version,
        policy_version=snapshot.policy_version,
        currency="EUR",
        amount_cents=data["proposed_cents"],
        evidence_ids=snapshot.evidence_ids,
        operation_key=data["operation_key"],
    )
    now = data["now"]
    approval = Approval(proposal.digest(), "reviewer-1", now + 60, True)
    workflow = Dispatcher(reviewers=frozenset({"reviewer-1"}), max_calls=2)
    writes: list[str] = []

    def provider(action: Proposal) -> str:
        writes.append(action.operation_key)
        return f"refund-{len(writes)}"

    def uncertain_provider(action: Proposal) -> str:
        writes.append(action.operation_key)
        raise TimeoutError("simulated acknowledgement loss")

    results: list[dict[str, Any]] = []

    def record(
        name: str,
        action: Proposal,
        consent: Approval | None,
        *,
        shadow: bool = False,
        uncertain: bool = False,
    ) -> None:
        result = workflow.dispatch(
            action,
            snapshot,
            consent,
            now=now,
            shadow=shadow,
            provider=uncertain_provider if uncertain else provider,
        )
        results.append({"case": name, **asdict(result), "provider_calls": workflow.calls})

    record("shadow", proposal, None, shadow=True)
    record("missing-approval", proposal, None)
    record("approved", proposal, approval)
    record("replay", proposal, approval)
    record("changed-payload", replace(proposal, amount_cents=proposal.amount_cents + 1), approval)
    stale = replace(proposal, operation_key="stale", snapshot_version="old")
    record("stale-snapshot", stale, approval)
    uncertain = replace(proposal, operation_key="uncertain")
    uncertain_approval = replace(approval, proposal_digest=uncertain.digest())
    record("acknowledgement-lost", uncertain, uncertain_approval, uncertain=True)
    record("uncertain-replay", uncertain, uncertain_approval)
    exhausted = replace(proposal, operation_key="over-budget")
    record("budget-exhausted", exhausted, replace(approval, proposal_digest=exhausted.digest()))
    return {
        "proof": "deterministic offline control-flow simulation",
        "case_id": data["case_id"],
        "snapshot_version": snapshot.version,
        "results": results,
        "simulated_write_attempts": writes,
        "limits": [
            "no model or external provider executed",
            "approval identity is a trusted fixture, not an authentication implementation",
            "ledger is in memory; no concurrency or crash-durability claim",
            "refund eligibility and source freshness require real authoritative systems",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    text = stable_json(analyze(json.loads(args.input.read_text(encoding="utf-8"))))
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
