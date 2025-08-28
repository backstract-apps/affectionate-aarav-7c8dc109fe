from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Profiles(BaseModel):
    name: Optional[str]=None
    gender: Optional[str]=None


class ReadProfiles(BaseModel):
    name: Optional[str]=None
    gender: Optional[str]=None
    class Config:
        from_attributes = True




class PutProfilesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    gender: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    name: Optional[str]=None
    gender: Optional[str]=None

    class Config:
        from_attributes = True

