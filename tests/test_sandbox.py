from src.sandbox import run
from src.schemas import CodeArtifact
def execute(code,test): return run(CodeArtifact(implementation_code=code,test_code=test,iteration=1))
def test_pass(): assert execute('x=1','from solution import x\ndef test_x(): assert x==1').tests_passed
def test_failure():
    r=execute('x=1','from solution import x\ndef test_x(): assert x==2'); assert not r.tests_passed and 'AssertionError' in r.output
def test_timeout(): assert execute('while True: pass','import solution').exit_code==124
