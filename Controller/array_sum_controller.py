from django.db.models.expressions import result
from fastapi import APIRouter, HTTPException

from Model.array_sum_model import ArraySum
from Services.array_sum_services import array_sum_service

router = APIRouter(prefix='/array_sum')


@router.post('/array_summation')
def array_present_or_not(data:ArraySum):
    if len(data.arr) == 0:
        raise HTTPException(status_code=400, detail="Array cannot be empty")

    result = array_sum_service.arr_sum(data.arr)

    return {
        'Index found at': result
    }
