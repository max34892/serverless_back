from http.client import HTTPException

from fastapi import APIRouter
from Model.string_reversal_model import string_reversal
from Services.string_reversal_services import string_reverse

router = APIRouter(prefix="/string_reversal")

@router.post('/reverse')
def string_or_not(s:str):
    if len(s) <= 1:
        raise HTTPException(status_code=400,detail ='please enter characters greater than 1')

    result = string_reverse.reverse(s)

    return {
        'The result is:' : s
    }

