"""Offline example of a proposal separated from authority and dispatch.

The ledger is process-local. A production dispatcher needs durable atomic
reservation, authenticated approvals, and provider-side idempotency.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from dataclasses import asdict, dataclass
from enum import StrEnum


def _text(value: str) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _integer(value: int) -> bool:
    return type(value) is int


@dataclass(frozen=True)
class Snapshot:
    tenant: str
    account: str
    version: str
    policy_version: str
    currency: str
    refundable_cents: int
    evidence_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        if not all(_text(v) for v in (self.tenant, self.account, self.version, self.policy_version)):
            raise ValueError("snapshot identity and versions must be nonempty strings")
        if self.currency != "EUR":
            raise ValueError("this example supports EUR only")
        if not _integer(self.refundable_cents) or self.refundable_cents < 0:
            raise ValueError("refundable_cents must be a nonnegative integer")
        if (
            not isinstance(self.evidence_ids, tuple)
            or not self.evidence_ids
            or not all(_text(v) for v in self.evidence_ids)
        ):
            raise ValueError("snapshot evidence is required")


@dataclass(frozen=True)
class Proposal:
    tenant: str
    account: str
    snapshot_version: str
    policy_version: str
    currency: str
    amount_cents: int
    evidence_ids: tuple[str, ...]
    operation_key: str

    def __post_init__(self) -> None:
        values = (
            self.tenant,
            self.account,
            self.snapshot_version,
            self.policy_version,
            self.currency,
            self.operation_key,
        )
        if not all(_text(v) for v in values):
            raise ValueError("proposal identity, versions, currency, and key are required")
        if not _integer(self.amount_cents) or self.amount_cents <= 0:
            raise ValueError("amount_cents must be a positive integer")
        if (
            not isinstance(self.evidence_ids, tuple)
            or not self.evidence_ids
            or not all(_text(v) for v in self.evidence_ids)
        ):
            raise ValueError("proposal evidence is required")

    def digest(self) -> str:
        payload = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Approval:
    """Trusted application input, never a field accepted from model output."""

    proposal_digest: str
    reviewer: str
    expires_at: int
    granted: bool

    def __post_init__(self) -> None:
        if not _text(self.proposal_digest) or not _text(self.reviewer):
            raise ValueError("approval digest and reviewer are required")
        if not _integer(self.expires_at) or type(self.granted) is not bool:
            raise ValueError("approval expiry must be an integer and granted must be boolean")


class Status(StrEnum):
    BLOCKED = "blocked"
    SHADOW = "shadow"
    COMPLETED = "completed"
    RECONCILE = "reconcile"


@dataclass(frozen=True)
class Outcome:
    status: Status
    reason: str
    receipt: str | None = None


@dataclass(frozen=True)
class LedgerEntry:
    digest: str
    outcome: Outcome


class Dispatcher:
    """Single-process simulator. The caller owns identity and snapshot freshness."""

    def __init__(self, *, reviewers: frozenset[str], max_calls: int = 1) -> None:
        if not _integer(max_calls) or max_calls < 0:
            raise ValueError("max_calls must be a nonnegative integer")
        if not isinstance(reviewers, frozenset) or not reviewers or not all(_text(v) for v in reviewers):
            raise ValueError("reviewers must be a nonempty frozenset of authorized reviewer names")
        self.reviewers = reviewers
        self.max_calls = max_calls
        self.calls = 0
        self.ledger: dict[tuple[str, str], LedgerEntry] = {}

    def dispatch(
        self,
        proposal: Proposal,
        snapshot: Snapshot,
        approval: Approval | None,
        *,
        now: int,
        shadow: bool,
        provider: Callable[[Proposal], str],
    ) -> Outcome:
        if not _integer(now) or type(shadow) is not bool:
            raise ValueError("now must be an integer and shadow must be boolean")
        digest = proposal.digest()
        key = (proposal.tenant, proposal.operation_key)
        previous = self.ledger.get(key)
        if previous is not None and previous.digest != digest:
            return Outcome(Status.BLOCKED, "idempotency key conflicts with an earlier payload")
        if (proposal.tenant, proposal.account) != (snapshot.tenant, snapshot.account):
            return Outcome(Status.BLOCKED, "tenant or account mismatch")
        if (proposal.snapshot_version, proposal.policy_version) != (
            snapshot.version,
            snapshot.policy_version,
        ):
            return Outcome(Status.BLOCKED, "stale snapshot or policy")
        if proposal.currency != snapshot.currency or proposal.amount_cents > snapshot.refundable_cents:
            return Outcome(Status.BLOCKED, "currency or refund limit violation")
        if not set(proposal.evidence_ids).issubset(snapshot.evidence_ids):
            return Outcome(Status.BLOCKED, "unsupported evidence reference")
        if shadow:
            return Outcome(Status.SHADOW, "validated proposal; no write attempted")
        if previous is not None:
            return previous.outcome
        if approval is None:
            return Outcome(Status.BLOCKED, "approval required")
        if (
            not approval.granted
            or approval.reviewer not in self.reviewers
            or approval.proposal_digest != digest
            or approval.expires_at <= now
        ):
            return Outcome(Status.BLOCKED, "approval denied, untrusted, changed, or expired")
        if self.calls >= self.max_calls:
            return Outcome(Status.BLOCKED, "tool call budget exhausted")

        pending = Outcome(Status.RECONCILE, "write pending; reconcile before retry")
        self.ledger[key] = LedgerEntry(digest, pending)
        self.calls += 1
        try:
            receipt = provider(proposal)
        except (TimeoutError, ConnectionError) as exc:
            outcome = Outcome(Status.RECONCILE, f"write outcome unknown: {type(exc).__name__}")
        else:
            if not _text(receipt):
                outcome = Outcome(Status.RECONCILE, "provider returned an invalid receipt")
            else:
                outcome = Outcome(Status.COMPLETED, "provider confirmed write", receipt)
        self.ledger[key] = LedgerEntry(digest, outcome)
        return outcome
