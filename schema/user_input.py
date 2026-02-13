from pydantic import BaseModel, Field, computed_field
from typing import Annotated


class PasswordInput(BaseModel):
    password: Annotated[
        str,
        Field(..., min_length=1, description="The password to analyze")
    ]

    @computed_field
    @property
    def length(self) -> int:
        return len(self.password)

    @computed_field
    @property
    def lowercase_freq(self) -> float:
        if len(self.password) == 0:
            return 0.0
        return len([c for c in self.password if c.islower()]) / len(self.password)

    @computed_field
    @property
    def has_uppercase(self) -> bool:
        return any(c.isupper() for c in self.password)

    @computed_field
    @property
    def has_digit(self) -> bool:
        return any(c.isdigit() for c in self.password)

    @computed_field
    @property
    def has_special(self) -> bool:
        return any(not c.isalnum() for c in self.password)
