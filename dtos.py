
from pydantic import BaseModel

class DTOS (BaseModel):
    id : int
    name: str
    price : float = 0
    description : str
    