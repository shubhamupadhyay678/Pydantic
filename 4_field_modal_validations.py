# custom and modal valiadtion

from pydantic import BaseModel, Field, field_validator, field_serializer

class Registration(BaseModel):
    userName: str = Field(..., min_length=8)
    password: int
    re_password: int
    mobile: int 

    @field_validator("mobile")
    def validate_mobile(cls, value):
        if len(str(value)) != 10:
            raise ValueError("enter number must be 10 digit")
        if str(value)[0] not in [9,7,8]:
            raise ValueError("incorrect mobile start value")
        
        return value

new_resiter = Registration(userName='shubhamstr', password='123', re_password=123, mobile=9565656477)
print(new_resiter)

# validate start and end Date 
#  validate the password and repassword matching