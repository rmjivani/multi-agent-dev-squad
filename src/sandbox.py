import subprocess, tempfile, uuid, re, threading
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
        output = bytearray()
        try:
            with subprocess.Popen(command, shell=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) as process:
                def drain():
                    while chunk := process.stdout.read(4096):
                        output.extend(chunk)
                        if len(output)>12000:
                            del output[:-12000]
                reader=threading.Thread(target=drain, daemon=True)
                reader.start()
                try:
                    exit_code=process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
                    return Execution(124,'Execution timed out after 10 seconds')
                finally:
                    reader.join(timeout=1)
            text=output.decode(errors='replace')
            summaries=[line for line in text.splitlines() if re.search(r'\b\d+ (?:passed|failed|errors?)\b',line)]
            counts={key:int(n) for n,key in re.findall(r'(\d+) (passed|failed|error|errors)',summaries[-1] if summaries else '')}
            failed=counts.get('failed',0)+counts.get('error',0)+counts.get('errors',0)
            return Execution(exit_code,text,counts.get('passed',0)+failed,failed)
        finally:
            try:
                subprocess.run(['docker','rm','-f',name],capture_output=True,timeout=5,check=False)
            except (OSError, subprocess.TimeoutExpired):
                pass
