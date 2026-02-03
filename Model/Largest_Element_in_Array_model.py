from pydantic import BaseModel
from typing import List

class ArrayInput(BaseModel):
    arr: List[int]
