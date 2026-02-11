from typing import List
from domain.models.client import Clients

class ClientsRepositorySpy():

    def __init__(self):
        self.insert_client_attributes = {}
        self.select_client_attributes = {}
        self.update_client_attributes = {}
        self.delete_client_attributes = {}
        
    def insert_client(self, first_name: str, last_name: str, phone_number: str):
        self.insert_client_attributes["name"] = first_name    
        self.insert_client_attributes["last_name"] = last_name   
        self.insert_client_attributes["phone"] = phone_number
  
    def select_client(self, first_name: str) -> List[Clients]:
        self.select_client_attributes["name"] = first_name
        return [
            Clients(25, first_name, 'last', '9999'),
            Clients(27, first_name, 'last_2', '8888')
        ]
    
    def update_client(self, id: int, phone: str):
        self.update_client_attributes = {
            "id": id,
            "phone": phone,
        }

    def delete_client(self, id: int):
        self.delete_client_attributes = {
            "id": id
        }