from fastapi import Request,HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError
async def http_exception_handler(request:Request,exc:HTTPException):
    return JSONResponse(status_code=exc.status_code,
    content={"status":"error","message":exc.detail,"code":"HTTP_ERROR"})

async def validation_handler(request:Request,exc:RequestValidationError):
    return JSONResponse(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
    content={"status":"error","message":"incorrect data","code":"VALIDATION_ERROR","details":exc.errors()})

async def database_handler(request:Request,exc:SQLAlchemyError):
    return JSONResponse(status_code=exc.status_code,
    content={"status":"error","message":"database error","code":"DB_ERROR"})

async def global_handler(request:Request,exc:Exception):
    return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    content={"status":"error","message":"inner database error","code":"INTERNAL_ERROR"})