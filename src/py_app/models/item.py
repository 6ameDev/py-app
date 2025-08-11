import uuid
from typing import List, Optional

from pydantic import BaseModel, Field, field_validator


class Item(BaseModel):
    id: Optional[str] = None
    name: str = Field(..., min_length=1, max_length=50)
    price: float = Field(..., gt=0)
    tags: List[str] = []

    def gen_id(self):
        if not self.id:
            self.id = str(uuid.uuid4())

    @field_validator("name")
    @classmethod
    def strip_name(cls, v):
        return v.strip()
