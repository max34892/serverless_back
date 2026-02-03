from fastapi import APIRouter, HTTPException
from Model.min_max_model import MinMaxRequest
from Services.min_max_services import MinMaxService

router = APIRouter(prefix="/minmax", tags=["Min Max"])

@router.post("/find")
def find_min_max(data: MinMaxRequest):

    if len(data.arr) == 0:
        raise HTTPException(
            status_code=400,
            detail="Array cannot be empty"
        )

    mn, mx = MinMaxService.find_min_max(data.arr)

    return {
        "minimum": mn,
        "maximum": mx
    }
