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
