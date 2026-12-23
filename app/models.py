from typing import Optional

from pydantic import BaseModel, Field


class BirthChartRequest(BaseModel):
    name: str = Field(..., examples=["Nazar"])
    year: int = Field(..., ge=1900, le=2100, examples=[2005])
    month: int = Field(..., ge=1, le=12, examples=[7])
    day: int = Field(..., ge=1, le=31, examples=[25])
    hour: int = Field(..., ge=0, le=23, examples=[11])
    minute: int = Field(..., ge=0, le=59, examples=[0])
    city: Optional[str] = Field(default=None, examples=["Mersin"])
    latitude: Optional[float] = Field(default=None, examples=[36.8121])
    longitude: Optional[float] = Field(default=None, examples=[34.6415])
