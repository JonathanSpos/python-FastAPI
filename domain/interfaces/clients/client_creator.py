from abc import ABC, abstractmethod
from typing import Dict

class ClientCreatorInterface(ABC):

    @abstractmethod
    def create(self, name: str, last_name: str, phone: str) -> Dict: pass