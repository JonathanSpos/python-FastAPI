from pydantic import BaseModel, Field

class ClientsCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=18)
    last_name: str = Field(min_length=1, max_length=18)
    phone: str = Field(min_length=1, max_length=11)

class ClientUpdatePhoneRequest(BaseModel):
    phone: str = Field(min_length=1, max_length=11)

class ClientAttributes(BaseModel):
    id: int
    name: str
    last_name: str
    phone: str

class ClientEnvelope(BaseModel):
    type: str = "Clients"
    count: int
    attributes: list[ClientAttributes]