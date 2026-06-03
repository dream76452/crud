from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from database import engine
from routers import router as main_router
from models import Base
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from auth import router
from sqlalchemy.exc import SQLAlchemyError
from exceptions import http_exception_handler,validation_handler,database_handler,global_handler

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(router)
app.include_router(main_router)
app.add_exception_handler(HTTPException,http_exception_handler)
app.add_exception_handler(RequestValidationError,validation_handler)
app.add_exception_handler(SQLAlchemyError,database_handler)
app.add_exception_handler(Exception,global_handler)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000", "http://127.0.0.1:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
if __name__=="__main__":
    uvicorn.run("main:app",reload=True,port=8000,host="0.0.0.0")
