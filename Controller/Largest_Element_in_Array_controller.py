from fastapi import APIRouter, HTTPException

from Model.Largest_Element_in_Array_model import ArrayInput
from Services.Largest_Element_in_Array_services import ArrayService

router = APIRouter(prefix="/array", tags=["Array Problems"])

@router.post("/largest")
def largest_element(data: ArrayInput):
    if not data.arr:
        raise HTTPException(status_code=400, detail="Array cannot be empty")

    result = ArrayService.find_largest(data.arr)

    return {
        "input_array": data.arr,
        "largest_element": result
    }
