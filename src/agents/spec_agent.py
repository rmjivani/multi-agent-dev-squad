from .common import ask
from src.schemas import SpecArtifact
def specify(request):
    return ask('You are a product specification engineer. Define deterministic acceptance criteria, interfaces and edge cases for a Python standard-library algorithm. Do not implement code.', {'request':request}, SpecArtifact)
