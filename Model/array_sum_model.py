from pydantic import BaseModel

class ArraySum(BaseModel):
    arr : list[int]