
from pydantic import BaseModel, Field, model_validator
from typing import Literal

class student(BaseModel):

    study_hours_per_day: float = Field(ge=0, le=24)
    attendance_percentage: float = Field(ge=0, le=100)
    previous_exam_marks: float = Field(ge=0, le=100)
    assignment_completion_percentage: float = Field(ge=0, le=100)
    sleep_hours_per_day: float = Field(ge=0, le=24)

    class_participation: Literal["Low", "Medium", "High"]
    internet_access: Literal["No", "Yes"]

    extracurricular_hours_per_week: float = Field(ge=0, le=168)

    @model_validator(mode="after")
    def map_categorical_values(self):

        participation_mapping = {
            "Low": 0,
            "Medium": 1,
            "High": 2
        }

        internet_mapping = {
            "No": 0,
            "Yes": 1
        }

        self.class_participation = participation_mapping[
            self.class_participation
        ]

        self.internet_access = internet_mapping[
            self.internet_access
        ]

        return self
