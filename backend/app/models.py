"""Pydantic v2 schemas for request/response validation.

The `PositiveFloat` type ensures the API rejects zero and negative inputs
with a 422 Unprocessable Entity response before any of our code runs.
"""

from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

PositiveFloat = Annotated[float, Field(gt=0, description="Must be strictly greater than 0")]


class BlockCoefficientInput(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {"volume": 12480, "length": 120, "beam": 20, "draught": 8}
        }
    )
    volume: PositiveFloat
    length: PositiveFloat
    beam: PositiveFloat
    draught: PositiveFloat


class DisplacementInput(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={"example": {"volume": 10000, "water_density": 1025.0}}
    )
    volume: PositiveFloat
    water_density: PositiveFloat = 1025.0


class FroudeInput(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={"example": {"velocity": 12.86, "length": 200}}
    )
    velocity: PositiveFloat
    length: PositiveFloat


class ReynoldsInput(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {"velocity": 10, "length": 100, "kinematic_viscosity": 1.19e-6}
        }
    )
    velocity: PositiveFloat
    length: PositiveFloat
    kinematic_viscosity: PositiveFloat = 1.19e-6


class WettedSurfaceInput(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={"example": {"length": 200, "draught": 10, "volume": 30000}}
    )
    length: PositiveFloat
    draught: PositiveFloat
    volume: PositiveFloat


class MidshipInput(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={"example": {"midship_area": 155, "beam": 20, "draught": 8}}
    )
    midship_area: PositiveFloat
    beam: PositiveFloat
    draught: PositiveFloat


class CalculationResult(BaseModel):
    """Uniform response envelope for every calculation endpoint."""

    name: str
    value: float
    unit: str
    formula: str
    description: str
