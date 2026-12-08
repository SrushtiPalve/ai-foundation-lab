# To put validation to the data we use Pydantic
# Datatype specified when creating a class is only hinting at what data is expected(type hinting)
# Pydantic puts the validation and makes it easier to raise errors

# importing from pydantic

from pydantic import BaseModel, EmailStr, PositiveInt

# creating a class

class GeminiResponse(BaseModel):
    output: str
    tokens: PositiveInt
    email: EmailStr
    status: bool

res1 = GeminiResponse(
    output = "Hello!",
    tokens = 100,
    email = "model@test.com",
    status = True
)
print (res1)

# pydantic also automatically casts the correct data type if the LLM accidentally outputs a string

res2 = GeminiResponse(
    output = "Hello!",
    tokens = "100",
    email = "model@test.com",
    status = "True"
)
print (res2)