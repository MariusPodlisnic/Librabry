from pydantic import BaseModel, ConfigDict, EmailStr, field_validator, model_validator

class AuthorBase(BaseModel):
    name:str
    country:str
    @field_validator("name")
    @classmethod
    def validate_name(cls,name:str):
        if len(name) > 255:
            raise ValueError("Name must contain at most 255 characters.")
        return name

    @field_validator("country")
    @classmethod
    def validate_country(cls,country:str):
        if len(country) > 100:
            raise ValueError("Country must contain at most 100 characters.")
        return country
    
class AuthorCreate(AuthorBase):
    pass

class AuthorResponse(AuthorBase):
    id:int
    model_config = ConfigDict(from_attributes=True)