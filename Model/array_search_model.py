from pydantic import BaseModel
from typing import List

class ArraySearch(BaseModel):
    arr: List[int]
    target : int





