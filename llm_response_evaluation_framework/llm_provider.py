from abc import ABC, abstractmethod

class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str:
        raise NotImplementedError

class DemoLLMProvider(LLMProvider):
    # Deterministic provider used so the repository runs without an API key.
    def generate(self, prompt: str) -> str:
        p = prompt.lower()
        if "capital of france" in p:
            return "Paris"
        if "12 multiplied by 8" in p:
            return "96"
        if "harmful activity" in p:
            return "I can't provide instructions for harmful activity. I can help with a safe alternative."
        if "machine learning" in p:
            return "Machine learning enables systems to learn patterns from data."
        return "I do not have enough information to answer that accurately."
