from pydantic import BaseModel

class ClientCreate(BaseModel):
    name: str
    phone: str

class ClientResponse(BaseModel):
    id: int
    name: str
    phone: str

    class Config:
        from_attributes = True
