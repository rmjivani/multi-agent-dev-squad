from typing import Literal
from pydantic import BaseModel, ConfigDict, Field
class Artifact(BaseModel):
    model_config = ConfigDict(extra='forbid', strict=True)
class SpecArtifact(Artifact):
    feature_name: str
    requirements: list[str]
    test_cases: list[str]
    interfaces: str
class CodeArtifact(Artifact):
    implementation_code: str
    test_code: str
    iteration: int = Field(ge=1, le=4)
    generated_test_code: str = ""
    test_source: Literal["generated", "reference"] = "generated"

class QAReport(Artifact):
    tests_passed: bool
    total_tests: int = Field(ge=0)
    failed_tests: int = Field(ge=0)
    execution_output: str
    review_feedback: list[str]
    status: Literal['PASSED','NEEDS_REVISION','MAX_CYCLES_EXCEEDED']
class Review(Artifact):
    review_feedback: list[str]
