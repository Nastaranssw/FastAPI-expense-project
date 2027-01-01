from pydantic import BaseModel, Field, field_validator


class ExpenseModels(BaseModel):
    description : str
    amount : float = Field(gt= 0)


    @field_validator("description")
    @classmethod
    def validate_description(cls, value):
        if value.strip() == "":
            raise ValueError("invalid description")
        return value.strip()

class ExpenseCreated(ExpenseModels):
    pass
class ExpenseResponse(ExpenseModels):
    id : int
class ExpenseUpdate(ExpenseModels):
    description : str | None = Field(default= None, min_length= 3, max_length= 100)
    amount : float | None = Field(default= None, gt= 0)