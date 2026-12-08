import os, json
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
def ask(role, payload, schema):
    response = OpenAI(timeout=60, max_retries=0).beta.chat.completions.parse(model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'), messages=[{'role':'system','content':role},{'role':'user','content':json.dumps(payload)}], response_format=schema)
    result = response.choices[0].message.parsed
    if result is None: raise RuntimeError('Model did not return an artifact')
    return result
