from abc import ABC, abstractmethod
from typing import Dict

class OrderFinderInterface(ABC):

    @abstractmethod
    def find(self, client_id: int) -> Dict: pass