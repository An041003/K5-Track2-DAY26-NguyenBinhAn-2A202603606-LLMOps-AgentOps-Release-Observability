"""Day26 B1: regression tests added with AI assistance; no live evidence."""
from lab.canary import StickyRouter


def session_in_bucket(router, low, high):
    return next(f"ticket-{i}" for i in range(10000)
                if low <= router.bucket(f"ticket-{i}") < high)


def test_existing_stable_stays_stable_through_five_25_50_percent_ramp():
    router = StickyRouter()
    session = session_in_bucket(router, 5, 25)
    router.set_percent(5)
    assert router.assign(session) == "stable"
    for percent in (25, 50):
        router.set_percent(percent)
        assert router.assign(session) == "stable"
    new_session = next(f"new-{i}" for i in range(10000)
                       if router.bucket(f"new-{i}") < 50)
    assert router.assign(new_session) == "canary"


def test_abort_drains_sorted_and_preserves_open_sessions():
    router = StickyRouter()
    router.set_percent(100)
    for session in ("z-ticket", "a-ticket"):
        assert router.assign(session) == "canary"
    assert router.abort() == ["a-ticket", "z-ticket"]
    assert router.aborted and router.canary_percent == 0
    assert router.assign("a-ticket") == "canary"
    router.set_percent(100)
    assert router.assign("new-ticket") == "stable"
    router.end_session("a-ticket")
    assert router.assign("a-ticket") == "stable"
    assert router.abort() == ["z-ticket"]


def test_bucket_equal_to_percent_is_stable_and_ended_session_can_reenter():
    router = StickyRouter()
    session = "boundary-ticket"
    bucket = router.bucket(session)
    router.set_percent(bucket)
    assert router.assign(session) == "stable"
    router.end_session(session)
    router.set_percent(bucket + 1)
    assert router.assign(session) == "canary"
