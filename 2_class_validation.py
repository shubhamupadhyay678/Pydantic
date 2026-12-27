from pydantic import BaseModel
from typing import List

class User(BaseModel):
    name: str
    age: int
    is_active: bool

user = User (
    name='shubham',
    age=49,
    is_active="True" #auto convert to bool
)

print(user)

# if i left any key value is showin error 
#positive int 

class Order(BaseModel):
    product_ids: List[int]

order = Order(product_ids=[2,4,6])
print(order)

# optional fields type of strings -- by default None 