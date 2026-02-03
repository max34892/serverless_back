from fastapi import APIRouter

from Model.number_model import NumberInput
from Services.number_service import NumberService

router = APIRouter(prefix="/numbers" )

@router.post("/even-odd")
def even_odd(data: NumberInput):
    result = NumberService.check_even_odd(data.number)
    return {
        "number": data.number,
        "result": result
    }

@router.post("/prime")
def prime_check(data: NumberInput):
    result = NumberService.check_prime(data.number)
    return {
        "number": data.number,
        "result": result
    }
