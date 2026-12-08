from src.agents.spec_agent import specify
from src.agents.coder_agent import code
from src.agents.reviewer_agent import review
MAX_ITERATIONS=4
def execute(request, inject=False, emit=lambda *args:None, spec_agent=specify, coder=code, reviewer=review):
    spec=spec_agent(request); emit('spec',spec)
    artifact=qa=None
    for iteration in range(1,MAX_ITERATIONS+1):
        artifact=coder(spec,artifact,qa,iteration)
        if inject and iteration==1:
            artifact=artifact.model_copy(update={'implementation_code':artifact.implementation_code+'\nraise RuntimeError("Injected first-pass defect")\n'})
        emit('code',artifact)
        qa=reviewer(artifact)
        if qa.status!='PASSED' and iteration==MAX_ITERATIONS:
            qa=qa.model_copy(update={'status':'MAX_CYCLES_EXCEEDED'})
        emit('qa',qa)
        if qa.status=='PASSED': break
    return spec,artifact,qa
