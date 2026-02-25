from .types import HttpBadRequestError, HttpNotFoundError
from fastapi import HTTPException

def handle_errors(error: Exception):
    msg = str(error)
    
    if isinstance(error, (HttpNotFoundError, HttpBadRequestError)):
        raise HTTPException(status_code=error.status_code, detail=msg)
    raise HTTPException(status_code=500, detail=msg)