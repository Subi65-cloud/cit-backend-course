from pydantic import BaseModel, Field
from typing import Optional, Literal

# Define your allowed Path A categories strictly
CategoryType = Literal["Tech", "Web Dev", "Mobile App", "Design"]

class GigBase(BaseModel):
    # Title must be a string and cannot be completely empty
    title: str = Field(..., min_length=3, max_length=100, description="The title of the freelance gig")
    
    # Description is optional
    description: Optional[str] = Field(None, max_length=500, description="Detailed project description")
    
    # Category must strictly be one of the four choices in CategoryType
    category: CategoryType = Field(..., description="Must be Tech, Web Dev, Mobile App, or Design")
    
    # Budget must be a positive number greater than 0
    budget: float = Field(..., gt=0, description="Project budget in USD")

class GigCreate(GigBase):
    """Schema used when a client sends data to create a new gig"""
    pass

class GigResponse(GigBase):
    """Schema used when sending gig data back to the user (includes an ID)"""
    id: int

    class Config:
        from_attributes = True
        