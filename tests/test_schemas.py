import pytest
from pydantic import ValidationError
from src.schemas import CodeArtifact
def test_roundtrip():
    a=CodeArtifact(implementation_code='x=1',test_code='',iteration=1)
    assert CodeArtifact.model_validate_json(a.model_dump_json())==a
def test_invalid():
    with pytest.raises(ValidationError): CodeArtifact(implementation_code='x',test_code='',iteration=5)

from src.schemas import SpecArtifact, QAReport

def test_spec_validation():
    a=SpecArtifact(feature_name='demo',requirements=['one'],test_cases=['one'],interfaces='f()')
    assert SpecArtifact.model_validate_json(a.model_dump_json())==a
    with pytest.raises(ValidationError):
        SpecArtifact(feature_name='demo',requirements='one',test_cases=[],interfaces='')

def test_qa_validation():
    a=QAReport(tests_passed=True,total_tests=1,failed_tests=0,execution_output='',review_feedback=[],status='PASSED')
    assert QAReport.model_validate_json(a.model_dump_json())==a
    with pytest.raises(ValidationError):
        QAReport.model_validate({**a.model_dump(),'status':'UNKNOWN'})
