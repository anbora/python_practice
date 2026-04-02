from pydantic import BaseModel, Field


class UserModel(BaseModel):
    name: str = Field(..., alias="user_name")
    email: str = Field(..., alias="email")
    password: str = Field(..., alias="password")
    id: str = Field(..., alias="id")
    externalId: str = Field(..., alias="externalId")
    encryptedPassword: str = Field(..., alias="encryptedPassword")
    fullName: str | None = None  # Optional field, not annotated with JsonProperty

    class Config:
        allow_population_by_field_name = True  # Allows using both alias and actual attribute names
        json_encoders = {}  # You can define custom encoders if needed


# ✅ Example Usage:
user = UserModel(user_name="John Doe", email="john@example.com", password="secret", id="123", externalId="ext123",
                 encryptedPassword="xyz")
print(user.model_dump_json(by_alias=True, indent=2))  # JSON serialization with alias names
