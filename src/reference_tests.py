"""Independently reviewed acceptance tests for the Token Bucket demo."""

TOKEN_BUCKET_TESTS = '''
from concurrent.futures import ThreadPoolExecutor
from solution import TokenBucket


class FakeClock:
    def __init__(self):
        self.time = 0.0

    def __call__(self):
        return self.time

    def now(self):
        return self.time

    def advance(self, seconds):
        self.time += seconds


def make_bucket(capacity=5, refill_rate=2):
    clock = FakeClock()
    bucket = TokenBucket(
        capacity=capacity,
        refill_rate=refill_rate,
        clock=clock,
    )
    return bucket, clock


def test_initial_allowance():
    bucket, _ = make_bucket()
    assert bucket.allow(1) is True


def test_exhaustion():
    bucket, _ = make_bucket()
    assert bucket.allow(5) is True
    assert bucket.allow(1) is False


def test_deterministic_refill():
    bucket, clock = make_bucket()
    assert bucket.allow(5) is True
    clock.advance(1)
    assert bucket.allow(2) is True
    assert bucket.allow(1) is False


def test_fractional_refill():
    bucket, clock = make_bucket()
    assert bucket.allow(5) is True
    clock.advance(0.25)
    assert bucket.allow(1) is False
    clock.advance(0.25)
    assert bucket.allow(1) is True
    assert bucket.allow(1) is False


def test_burst_capacity():
    bucket, clock = make_bucket()
    assert bucket.allow(5) is True
    clock.advance(100)
    assert bucket.allow(6) is False
    assert bucket.allow(5) is True
    assert bucket.allow(1) is False


def test_thread_safety():
    bucket, _ = make_bucket(capacity=20)
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(
            lambda _: bucket.allow(1), range(40)
        ))
    assert sum(results) == 20


def test_token_accounting():
    bucket, clock = make_bucket()
    assert bucket.allow(3) is True
    clock.advance(1)
    assert bucket.allow(2) is True
    assert bucket.allow(1) is True
    assert bucket.allow(1) is True
    assert bucket.allow(1) is False
'''
