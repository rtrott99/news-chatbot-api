from abc import ABC, abstractmethod
from typing import Any, Dict


class Skill(ABC):
    """Base class for all chatbot skills."""

    name: str
    description: str

    @abstractmethod
    def execute(self, **kwargs) -> Dict[str, Any]:
        """Execute the skill with the given parameters."""
        raise NotImplementedError
