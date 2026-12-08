import subprocess, tempfile, uuid, re
from pathlib import Path
from dataclasses import dataclass
@dataclass
class Execution:
    exit_code: int
    output: str
    total: int = 0
    failed: int = 0
    @property
    def tests_passed(self): return self.exit_code == 0

def run(artifact):
    name = 'devsquad-' + uuid.uuid4().hex
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory)
        (path/'solution.py').write_text(artifact.implementation_code)
        (path/'test_solution.py').write_text(artifact.test_code)
        command = ['docker','run','--rm','--name',name,'--network','none','--read-only','--cap-drop','ALL','--security-opt','no-new-privileges','--memory','256m','--cpus','1','--pids-limit','32','--user','65534:65534','--tmpfs','/tmp:rw,noexec,nosuid,size=32m','-v',f'{directory}:/work:ro','-w','/work','devsquad-sandbox','python','-B','-m','pytest','-p','no:cacheprovider','-q','test_solution.py']
        path.chmod(0o755)
        try:
            result = subprocess.run(command,shell=False,capture_output=True,text=True,timeout=10)
            output = (result.stdout+'\n'+result.stderr)[-12000:]
            counts = {key:int(n) for n,key in re.findall(r'(\d+) (passed|failed|error|errors)',output.splitlines()[-2] if len(output.splitlines())>=2 else output)}
            failed=counts.get('failed',0)+counts.get('error',0)+counts.get('errors',0)
            return Execution(result.returncode,output,counts.get('passed',0)+failed,failed)
        except subprocess.TimeoutExpired:
            return Execution(124,'Execution timed out after 10 seconds')
        finally:
            subprocess.run(['docker','rm','-f',name],capture_output=True,timeout=5,check=False)
