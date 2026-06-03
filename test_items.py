import pytest
from httpx import AsyncClient,ASGITransport
from src.main import app
from database import engine
from models import Item,Base
#@pytest.fixture say that this is ready env
#scope="function" say that for every test this run separatly
#this create and drop db
@pytest.fixture(scope="function")
async def db_session():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
#AsyncClient(app=app,base_url="http://test") this create client
@pytest.mark.asyncio
async def test_create_item(db_session):
    transport=ASGITransport(app=app)
    async with AsyncClient(transport=transport,base_url="http://test") as client:
        response=await client.post("/items",json={"name":"Test","description":"pytest","price":0})
        assert response.status_code==200
        data=response.json()
        assert data["name"]=="Test"
        assert "id" in data 
@pytest.mark.asyncio
async def test_read_items(db_session):
    transport=ASGITransport(app=app)
    async with AsyncClient(transport=transport,base_url="http://test") as client:
        response=await client.get("/items?limit=5")
        assert response.status_code==200
        assert isinstance(response.json(),list)
@pytest.mark.asyncio
async def test_delete_item(db_session):
    transport=ASGITransport(app=app)
    async with AsyncClient(transport=transport,base_url="http://test") as client:
        response=await client.post("/items",json={"name":"book","description":"wood","price":100})
        my_id=response.json()["id"]
        response=await client.delete(f"/items/{my_id}")
        assert response.status_code==200
        assert response.json()=="Item has been deleted"
@pytest.mark.asyncio
async def test_update_item(db_session):
    transport=ASGITransport(app=app)
    async with AsyncClient(transport=transport,base_url="http://test") as client:
        response=await client.post("/items",json={"name":"book","description":"wood","price":100})
        assert response.status_code==200
        my_id=response.json()["id"]
        upd=await client.put(f"/items/{my_id}",json={"name":"book","description":"wood","price":1000})
        assert upd.json()=="Item has been updated"
