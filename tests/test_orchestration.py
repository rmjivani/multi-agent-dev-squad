from src.orchestrator import execute
from src.schemas import SpecArtifact,CodeArtifact,QAReport
def scenario(passes):
    calls=[]
    def spec(r): return SpecArtifact(feature_name=r,requirements=[],test_cases=[],interfaces='')
    def coder(s,p,q,i):
        calls.append(i); return CodeArtifact(implementation_code='',test_code='',iteration=i)
    def review(a):
        ok=a.iteration>=passes
        return QAReport(tests_passed=ok,total_tests=1,failed_tests=int(not ok),execution_output='',review_feedback=[],status='PASSED' if ok else 'NEEDS_REVISION')
    return execute('demo',spec_agent=spec,coder=coder,reviewer=review)[2],calls
def test_clean():
    report,calls=scenario(1); assert report.status=='PASSED' and calls==[1]
def test_bound():
    report,calls=scenario(5); assert report.status=='MAX_CYCLES_EXCEEDED' and calls==[1,2,3,4]
def test_repair():
    report,calls=scenario(2); assert report.status=='PASSED' and calls==[1,2]

def test_acceptance_tests_frozen():
    seen=[]
    def spec(r): return SpecArtifact(feature_name=r,requirements=[],test_cases=[],interfaces='')
    def coder(s,p,q,i): return CodeArtifact(implementation_code='x=1',test_code=str(i),iteration=i)
    def review(a):
        seen.append(a.test_code)
        return QAReport(tests_passed=False,total_tests=1,failed_tests=1,execution_output='',review_feedback=[],status='NEEDS_REVISION')
    execute('demo',spec_agent=spec,coder=coder,reviewer=review)
    assert seen==['1']*4


def test_explicit_acceptance_test_modes():
    from src.reference_tests import TOKEN_BUCKET_TESTS

    def spec(r):
        return SpecArtifact(
            feature_name=r,
            requirements=[],
            test_cases=[],
            interfaces='',
        )

    def coder(s, p, q, i):
        return CodeArtifact(
            implementation_code='x=1',
            test_code=f'generated suite {i}',
            iteration=i,
        )

    for use_reference in (False, True):
        seen = []

        def review(a):
            seen.append(a)
            return QAReport(
                tests_passed=False,
                total_tests=1,
                failed_tests=1,
                execution_output='',
                review_feedback=[],
                status='NEEDS_REVISION',
            )

        execute(
            'Token Bucket using TokenBucket',
            spec_agent=spec,
            coder=coder,
            reviewer=review,
            use_reference_tests=use_reference,
        )

        assert len(seen) == 4

        expected = (
            TOKEN_BUCKET_TESTS
            if use_reference
            else 'generated suite 1'
        )

        assert all(a.test_code == expected for a in seen)
        assert all(
            a.test_source == (
                'reference' if use_reference else 'generated'
            )
            for a in seen
        )
        assert [
            a.generated_test_code for a in seen
        ] == [
            f'generated suite {i}' for i in range(1, 5)
        ]


def test_reference_mode_rejects_unrelated_request():
    import pytest

    with pytest.raises(ValueError):
        execute('Build a calculator', use_reference_tests=True)
