import sys
sys.path.insert(0, "../")
from fastapi import APIRouter,Depends,HTTPException,Query
from schemas import ItemS,ItemResponse
from models import Item
from database import get_db,AsyncSession
from typing import List
from sqlalchemy import select
from utils.security import get_current_user
from user import User

router=APIRouter()
@router.post("/items",response_model=ItemResponse)
async def create(item:ItemS,db:AsyncSession=Depends(get_db),current:User=Depends(get_current_user)):
    item=Item(**item.model_dump())
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item
@router.get("/item/{id}",response_model=ItemResponse)
async def read(id:int,db:AsyncSession=Depends(get_db),current:User=Depends(get_current_user)):
    item=(await db.get(Item,id))
    if not item:
        raise HTTPException(status_code=404,detail="Item not found")
    return item
@router.get("/items",response_model=List[ItemResponse])
async def read_all(db:AsyncSession=Depends(get_db),skip:int=Query(0,ge=0,description="How much items skip"),
                   limit:int=Query(20,ge=1,le=100,description="How much items"),
                   search:str|None=Query(None,description="Search by name"),current:User=Depends(get_current_user)):
    query=select(Item)
    if search:
        query=query.where(Item.name.ilike(f"%{search}%"))
    if not search:
        query=query.offset(skip).limit(limit)
    result=await db.execute(query)
    return result.scalars().all()

@router.put("/items/{id}")
async def update(id:int,item:ItemS,db:AsyncSession=Depends(get_db),current:User=Depends(get_current_user)):
    db_item=(await db.get(Item,id))
    if not db_item:
        raise HTTPException(status_code=404,detail="Item not found")
    for key,value in item.model_dump().items():
        setattr(db_item,key,value)
    await db.commit()
    return "Item has been updated"
    
@router.delete("/items/{id}")
async def delete(id:int,db:AsyncSession=Depends(get_db),current:User=Depends(get_current_user)):
    db_item=(await db.get(Item,id))
    if not db_item:
        raise HTTPException(status_code=404,detail="Item not found")
    await db.delete(db_item)
    await db.commit()
    return "Item has been deleted"
