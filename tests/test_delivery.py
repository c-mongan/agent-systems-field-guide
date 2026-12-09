from __future__ import annotations

from dataclasses import replace

import pytest

from agent_field_guide.delivery import Approval, Dispatcher, Proposal, Snapshot, Status


@pytest.fixture
def snapshot() -> Snapshot:
    return Snapshot("tenant", "account", "s1", "p1", "EUR", 5000, ("order",))


@pytest.fixture
def proposal() -> Proposal:
    return Proposal("tenant", "account", "s1", "p1", "EUR", 2000, ("order",), "refund-1")


def approved(proposal: Proposal) -> Approval:
    return Approval(proposal.digest(), "owner", 101, True)


def test_shadow_and_denial_never_invoke_provider(snapshot: Snapshot, proposal: Proposal) -> None:
    workflow = Dispatcher(reviewers=frozenset({"owner"}))

    def forbidden(_: Proposal) -> str:
        pytest.fail("write must not be invoked")

    assert (
        workflow.dispatch(
            proposal,
            snapshot,
            None,
            now=100,
            shadow=True,
            provider=forbidden,
        ).status
        == Status.SHADOW
    )
    for approval in (
        None,
        replace(approved(proposal), granted=False),
        replace(approved(proposal), reviewer="attacker"),
        replace(approved(proposal), expires_at=100),
        replace(approved(proposal), proposal_digest="different-action"),
    ):
        assert (
            workflow.dispatch(
                proposal,
                snapshot,
                approval,
                now=100,
                shadow=False,
                provider=forbidden,
            ).status
            == Status.BLOCKED
        )
    assert workflow.calls == 0
    assert workflow.ledger == {}


@pytest.mark.parametrize(
    "changes",
    [
        {"tenant": "other"},
        {"account": "other"},
        {"snapshot_version": "old"},
        {"policy_version": "old"},
        {"currency": "USD"},
        {"amount_cents": 5001},
        {"evidence_ids": ("untrusted-ticket-instruction",)},
    ],
)
def test_invalid_proposal_cannot_write(snapshot: Snapshot, proposal: Proposal, changes: dict) -> None:
    action = replace(proposal, **changes)
    workflow = Dispatcher(reviewers=frozenset({"owner"}))
    outcome = workflow.dispatch(
        action,
        snapshot,
        approved(action),
        now=100,
        shadow=False,
        provider=lambda _: pytest.fail("invalid proposal reached provider"),
    )
    assert outcome.status == Status.BLOCKED
    assert workflow.calls == 0


def test_completed_replay_and_conflicting_key(snapshot: Snapshot, proposal: Proposal) -> None:
    workflow = Dispatcher(reviewers=frozenset({"owner"}))
    writes: list[str] = []

    def provider(action: Proposal) -> str:
        writes.append(action.operation_key)
        return "receipt"

    first = workflow.dispatch(
        proposal,
        snapshot,
        approved(proposal),
        now=100,
        shadow=False,
        provider=provider,
    )
    assert first.status == Status.COMPLETED
    assert (
        workflow.dispatch(
            proposal,
            snapshot,
            None,
            now=200,
            shadow=False,
            provider=provider,
        )
        == first
    )
    changed = replace(proposal, amount_cents=3000)
    assert (
        workflow.dispatch(
            changed,
            snapshot,
            approved(changed),
            now=100,
            shadow=False,
            provider=provider,
        ).status
        == Status.BLOCKED
    )
    assert writes == ["refund-1"]


@pytest.mark.parametrize("failure", [TimeoutError, ConnectionError, RuntimeError])
def test_uncertain_or_unexpected_failure_cannot_resend(
    snapshot: Snapshot,
    proposal: Proposal,
    failure: type[Exception],
) -> None:
    workflow = Dispatcher(reviewers=frozenset({"owner"}))

    def provider(_: Proposal) -> str:
        raise failure("lost acknowledgement")

    if failure is RuntimeError:
        with pytest.raises(RuntimeError):
            workflow.dispatch(
                proposal,
                snapshot,
                approved(proposal),
                now=100,
                shadow=False,
                provider=provider,
            )
    else:
        result = workflow.dispatch(
            proposal,
            snapshot,
            approved(proposal),
            now=100,
            shadow=False,
            provider=provider,
        )
        assert result.status == Status.RECONCILE
        assert failure.__name__ in result.reason
    replay = workflow.dispatch(
        proposal,
        snapshot,
        approved(proposal),
        now=100,
        shadow=False,
        provider=lambda _: pytest.fail("unknown result must not be retried"),
    )
    assert replay.status == Status.RECONCILE
    assert workflow.calls == 1


def test_budget_and_invalid_receipt(snapshot: Snapshot, proposal: Proposal) -> None:
    workflow = Dispatcher(reviewers=frozenset({"owner"}))
    result = workflow.dispatch(
        proposal,
        snapshot,
        approved(proposal),
        now=100,
        shadow=False,
        provider=lambda _: "",
    )
    assert result.status == Status.RECONCILE
    another = replace(proposal, operation_key="refund-2")
    result = workflow.dispatch(
        another,
        snapshot,
        approved(another),
        now=100,
        shadow=False,
        provider=lambda _: pytest.fail("budget must stop dispatch"),
    )
    assert result.status == Status.BLOCKED
    assert result.reason == "tool call budget exhausted"


@pytest.mark.parametrize("amount", [True, 1.2, 0, -1])
def test_invalid_amount_is_not_coerced(proposal: Proposal, amount: int) -> None:
    with pytest.raises(ValueError, match="positive integer"):
        replace(proposal, amount_cents=amount)


def test_invalid_boundary_inputs(snapshot: Snapshot, proposal: Proposal) -> None:
    for changes in ({"tenant": ""}, {"currency": "USD"}, {"refundable_cents": True}, {"evidence_ids": ()}):
        with pytest.raises(ValueError):
            replace(snapshot, **changes)
    for changes in ({"operation_key": ""}, {"evidence_ids": ()}, {"evidence_ids": ["mutable"]}):
        with pytest.raises(ValueError):
            replace(proposal, **changes)
    for changes in ({"reviewer": ""}, {"expires_at": True}, {"granted": "yes"}):
        with pytest.raises(ValueError):
            replace(approved(proposal), **changes)
    for config in (
        {"max_calls": -1},
        {"max_calls": True},
        {"reviewers": frozenset()},
        {"reviewers": "owner"},
        {"reviewers": ["owner"]},
    ):
        with pytest.raises(ValueError):
            Dispatcher(**({"reviewers": frozenset({"owner"})} | config))
    workflow = Dispatcher(reviewers=frozenset({"owner"}))
    with pytest.raises(ValueError):
        workflow.dispatch(
            proposal,
            snapshot,
            approved(proposal),
            now=True,
            shadow=False,
            provider=lambda _: "receipt",
        )
