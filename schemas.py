from pydantic import BaseModel,Field
class ItemS(BaseModel):
    name:str=Field(...,min_length=1,max_length=100)
    description:str=Field(...,min_length=1,max_length=100)
    price:int=0

class ItemResponse(BaseModel):
     id:int
     name:str
     description:str
     price:int|None
     model_config={"from_attributes":True}