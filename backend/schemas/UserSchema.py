from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, EmailStr, Field, SecretStr


class Role(str, Enum):
    user = "user"
    tester = "tester"
    support = "support"
    manager = "manager"
    admin = "admin"


class PhoneContact(BaseModel):
    dial_code : str = Field(..., min_length=1, max_length=3, pattern=r"^\+?\d{1,6}$")
    phone_number : str = Field(..., min_length=6, max_length=20, pattern=r"^\d{6,20}$")


class Location(BaseModel):
    country: str = Field(..., min_length=2, max_length=80)
    city: str = Field(..., min_length=2, max_length=80)
    university: Optional[str] = Field(default=None, min_length=2, max_length=120)


class UserPublic(BaseModel):
    name: str
    last_name: str
    nick_name: str
    email: EmailStr
    location: Optional[Location] = None
    phone: Optional[PhoneContact] = None
    role: Role
    active_account: bool
    created_at: datetime
    updated_at: datetime


class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=60)
    last_name: str = Field(..., min_length=2, max_length=60)
    nick_name: str = Field(..., min_length=2, max_length=40)
    email: EmailStr
    password: SecretStr = Field(..., min_length=8, max_length=128)
    location: Optional[Location] = None
    phone: Optional[PhoneContact] = None
    role: Role = Role.student
    active_account: bool = True
    
    model_config = {
        "json_schema_extra" : {
            "example": {
                "name" : "John",
                "last_name" : "Doe",
                "nick_name" : "Doelin",
                "email" : "Doe@mail.com",
                "password" : "Doe123",
                "location" : {
                    "country" : "USA",
                    "city" : "San Franciso",
                    "university" : "Stanford university",
                },
                "phone" : {
                    "dial_code" : "1",
                    "phone_number" : "2135550123",
                },
                "role" : "user",
                "active_account" : True,
            }
        }
    }


class UserUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=60)
    last_name: Optional[str] = Field(default=None, min_length=2, max_length=60)
    nick_name: Optional[str] = Field(default=None, min_length=2, max_length=40)
    email: Optional[EmailStr] = None
    password: Optional[SecretStr] = Field(default=None, min_length=8, max_length=128)
    location: Optional[Location] = None
    phone: Optional[PhoneContact] = None
    role: Optional[Role] = None
    active_account: Optional[bool] = None
    
    model_config = {
        "json_schema_extra" : {
            "example": {
                "name" : "John",
                "last_name" : "Doe",
                "nick_name" : "Doelin",
                "email" : "Doe@mail.com",
                "password" : "Doe123",
                "location" : {
                    "country" : "USA",
                    "city" : "San Franciso",
                    "university" : "Stanford university",
                },
                "phone" : {
                    "dial_code" : "1",
                    "phone_number" : "2135550123",
                },
                "role" : "user",
                "active_account" : True,
            }
        }
    }


class UserResponse(BaseModel):
    message : str
    token: Optional[str]
    user_id : Optional[str]
    user_data : Optional[UserPublic]

    model_config = {
        "json_schema_extra" : {
            "example": {
                "message" : "OK!",
                "id" : "00001",
                "data" : {
                    "name" : "John",
                    "last_name" : "Doe",
                    "nick_name" : "Doelin",
                    "email" : "Doe@mail.com",
                    "password" : "Doe123",
                    "location" : {
                        "country" : "USA",
                        "city" : "San Franciso",
                        "university" : "Stanford university",
                    },
                    "phone" : {
                        "dial_code" : "1",
                        "phone_number" : "2135550123",
                    },
                    "role" : "user",
                    "active_account" : True,
                }
            }
        }
    }