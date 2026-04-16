from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Annotated, Literal, Optional
from config.city_tier import tier_1_cities, tier_2_cities

class UserInput(BaseModel):
    age: Annotated[int, Field(...,description="Age of the patient", gt=0, lt=150)]
    city: Annotated[str, Field(...,description="City where the patient resides")]
    weight: Annotated[float, Field(...,description="Weight of the patient in kg", gt=0)]
    height: Annotated[float, Field(...,description="Height of the patient in cm", gt=0)]
    income_lpa: Annotated[float, Field(...,description="Income of the patient in LPA", gt=0)]
    # smoker: Annotated[Literal["True","False"], Field(description="Whether the patient is a smoker or not")]
    smoker: Annotated[bool, Field(...,description="Whether the patient is a smoker or not")]
    occupation: Annotated[Literal["government_job","salaried","student","retired","unemployed","business_owner"], Field(...,description="Occupation of the patient")]


    @field_validator("city")
    def validate_city(cls, value):
        #change city in title case if not already
        if value.title() != value:
            return value.title()
    
    @computed_field
    @property
    def bmi(self) -> float:
        height_in_meters = self.height / 100
        return round(self.weight / (height_in_meters ** 2), 2)
    
    @computed_field
    @property
    def age_group(self) -> str:
            if self.age < 25:
                 return "young"
            elif self.age < 45:
                 return "adult"
            elif self.age < 60:
                 return "middle_aged"
            return "senior"
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        is_smoker = self.smoker
        if is_smoker and self.bmi > 30:
            return "high"
        elif is_smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"
        

    @computed_field
    @property
    def city_tier(self) -> str:
        
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3