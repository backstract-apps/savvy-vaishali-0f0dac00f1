from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    mobile: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    mobile: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuthOtp(BaseModel):
    email: str
    otp: str
    validity: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class Newtable(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None


class ReadNewtable(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Emp1(BaseModel):
    id: int
    email: Optional[str]=None
    password: Optional[str]=None


class ReadEmp1(BaseModel):
    id: int
    email: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    price: Optional[str]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    price: Optional[str]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None


class ReadStudents(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class AbgUsers(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None


class ReadAbgUsers(BaseModel):
    email: Optional[str]=None
    mobile: Optional[Union[int, float]]=None
    password: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time


class ReadMaysonPlatformAuth(BaseModel):
    email: str
    password: str
    is_verified: Optional[str]=None
    created_at: datetime.time
    class Config:
        from_attributes = True


class ItemsSold(BaseModel):
    quantity: Optional[Union[int, float]]=None
    price_per_item: Optional[Union[int, float]]=None
    price: Optional[float]=None


class ReadItemsSold(BaseModel):
    quantity: Optional[Union[int, float]]=None
    price_per_item: Optional[Union[int, float]]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class ShivamAuth(BaseModel):
    email: str
    password: str
    mobile: str


class ReadShivamAuth(BaseModel):
    email: str
    password: str
    mobile: str
    class Config:
        from_attributes = True




class PostEmp1(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmp1Id(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetEmp1IdQueryParams(BaseModel):
    """Query parameter validation for get_emp1_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmp1IdQueryParams(BaseModel):
    """Query parameter validation for delete_emp1_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
