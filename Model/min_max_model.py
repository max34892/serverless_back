from pydantic import BaseModel
from typing import List

class MinMaxRequest(BaseModel):
    arr: List[int]