from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str

class ResourceCreate(BaseModel):
    title: str
    description: str
    url: str
    is_published: bool = False

class ResourcePublish(BaseModel):
    is_published: bool