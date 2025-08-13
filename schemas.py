from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: str
    email: str
    password: str
    role_id: Optional[int]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password: str
    role_id: Optional[int]=None
    class Config:
        from_attributes = True




class PutUpdate(BaseModel):
    username: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsersCreate(BaseModel):
    username: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

