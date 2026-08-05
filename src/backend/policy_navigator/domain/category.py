from pydantic import BaseModel


class Category(BaseModel):
    id: int
    code: str
    name: str
    description: str
    display_order: int
