from .common import ask
from src.schemas import CodeArtifact
def code(spec, previous, qa, iteration):
    result = ask('You are a Python engineer. Generate solution.py and pytest test_solution.py importing solution. Use standard library only. Preserve acceptance criteria and existing tests; never weaken tests to pass. Repair the latest diagnostic. No network, subprocesses or external files.', {'spec':spec.model_dump(),'previous':previous.model_dump() if previous else None,'qa':qa.model_dump() if qa else None,'iteration':iteration}, CodeArtifact)
    return result.model_copy(update={'iteration':iteration})
