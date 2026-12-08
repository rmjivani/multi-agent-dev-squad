import streamlit as st
from src.orchestrator import execute
st.set_page_config(page_title='DevSquad AI',layout='wide')
st.title('DevSquad AI')
request=st.text_area('Software feature request','Build a thread-safe Token Bucket rate limiter with burst allowance and deterministic clock injection for refill tests.')
inject=st.checkbox('Inject first-pass defect')
if st.button('Launch development squad'):
    status=st.empty(); status.info('IN PROGRESS')
    spec,coder,qa=st.tabs(['Spec Board','Coder Terminal','QA Console'])
    timeline=st.container()
    def emit(kind,artifact):
        with timeline: st.write(kind.upper(),getattr(artifact,'iteration',''),getattr(artifact,'status',''))
        if kind=='spec':
            with spec: st.json(artifact.model_dump())
        elif kind=='code':
            status.info(f'IN PROGRESS — Iteration {artifact.iteration}/4')
            with coder:
                st.subheader(f'Iteration {artifact.iteration}'); st.code(artifact.implementation_code); st.code(artifact.test_code)
        else:
            with qa: st.code(artifact.execution_output); st.json(artifact.model_dump(exclude={'execution_output'}))
    try:
        _,artifact,report=execute(request,inject,emit)
        if report.status=='PASSED': status.success(f'CONVERGED — {artifact.iteration}/4')
        else: status.error('TERMINATED — MAX CYCLES')
    except Exception as exc: status.error(f'Execution error: {exc}')
