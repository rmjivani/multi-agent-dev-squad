import pytest
from pydantic import ValidationError
from src.schemas import CodeArtifact
def test_roundtrip():
    a=CodeArtifact(implementation_code='x=1',test_code='',iteration=1)
    assert CodeArtifact.model_validate_json(a.model_dump_json())==a
def test_invalid():
    with pytest.raises(ValidationError): CodeArtifact(implementation_code='x',test_code='',iteration=5)
