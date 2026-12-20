from pydantic import BaseModel, Field

class url(BaseModel):
    org_url : str
    short_url :str = Field(pattern = "^domain.com$")