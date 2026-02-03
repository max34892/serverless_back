
from fastapi import APIRouter, HTTPException

from Model.array_search_model import ArraySearch
from Services.array_search_service import array_search_service

router = APIRouter(prefix='/array_search')


@router.post('/searching_array_index')
def array_present_or_not(data:ArraySearch):
    if len(data.arr) == 0:
        raise HTTPException(status_code=400, detail="Array cannot be empty")
    if data.target <= 0:
        raise HTTPException(status_code=400, detail='Target must be greater than 1')

    result = array_search_service.betichod(data.arr, data.target)

    return {
        'Index found at': result
    }
