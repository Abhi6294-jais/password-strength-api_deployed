from pydantic import BaseModel, Field
from typing import Dict, Literal


class PasswordResponse(BaseModel):
    password: str = Field(..., example="P@ssw0rd123")
    strength: Literal["weak", "medium", "strong"]
    confidence: float = Field(
        ...,
        description="Model confidence score",
        example=0.94
    )
    class_probabilities: Dict[str, float] = Field(
        ...,
        example={"weak": 0.01, "medium": 0.05, "strong": 0.94}
    )
    features: Dict[str, float | bool]
