"""HullCalc API — naval-architecture parameter calculator.

Run locally:
    uvicorn app.main:app --reload

Interactive docs:
    http://localhost:8000/docs
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from . import calculations
from .models import (
    BlockCoefficientInput,
    CalculationResult,
    DisplacementInput,
    FroudeInput,
    MidshipInput,
    ReynoldsInput,
    WettedSurfaceInput,
)

app = FastAPI(
    title="HullCalc API",
    description=(
        "Naval-architecture parameter calculator. Endpoints for block coefficient, "
        "displacement, Froude number, Reynolds number, wetted surface area, and "
        "midship section coefficient."
    ),
    version="1.0.0",
)

# CORS — allow local React dev server + deployed Vercel + GitHub Pages domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "https://hullcalc.vercel.app",
    ],
    # Wildcard for any *.vercel.app and *.github.io — pre-configured so a
    # future GitHub Pages deploy works without touching backend code.
    allow_origin_regex=r"https://.*\.(vercel\.app|github\.io)",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["meta"])
def root() -> dict[str, str]:
    return {"service": "HullCalc API", "version": "1.0.0", "docs": "/docs"}


@app.get("/health", tags=["meta"])
def health_check() -> dict[str, str]:
    """Liveness probe for hosting platforms (Render/Fly)."""
    return {"status": "ok"}


def _wrap(name: str, value: float, unit: str, formula: str, description: str) -> CalculationResult:
    return CalculationResult(
        name=name, value=value, unit=unit, formula=formula, description=description
    )


@app.post("/api/v1/block-coefficient", response_model=CalculationResult, tags=["calculations"])
def api_block_coefficient(payload: BlockCoefficientInput) -> CalculationResult:
    try:
        value = calculations.block_coefficient(
            payload.volume, payload.length, payload.beam, payload.draught
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _wrap(
        name="Block Coefficient (Cb)",
        value=value,
        unit="dimensionless",
        formula="Cb = ∇ / (L × B × T)",
        description="Ratio of displaced volume to the bounding box of the underwater hull.",
    )


@app.post("/api/v1/displacement", response_model=CalculationResult, tags=["calculations"])
def api_displacement(payload: DisplacementInput) -> CalculationResult:
    try:
        value = calculations.displacement_mass(payload.volume, payload.water_density)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _wrap(
        name="Displacement (Δ)",
        value=value,
        unit="tonnes",
        formula="Δ = ρ × ∇ / 1000",
        description="Mass of water displaced by the ship (Archimedes).",
    )


@app.post("/api/v1/froude-number", response_model=CalculationResult, tags=["calculations"])
def api_froude(payload: FroudeInput) -> CalculationResult:
    try:
        value = calculations.froude_number(payload.velocity, payload.length)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _wrap(
        name="Froude Number (Fn)",
        value=value,
        unit="dimensionless",
        formula="Fn = V / √(g × L)",
        description="Speed measure controlling wave-making resistance.",
    )


@app.post("/api/v1/reynolds-number", response_model=CalculationResult, tags=["calculations"])
def api_reynolds(payload: ReynoldsInput) -> CalculationResult:
    try:
        value = calculations.reynolds_number(
            payload.velocity, payload.length, payload.kinematic_viscosity
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _wrap(
        name="Reynolds Number (Re)",
        value=value,
        unit="dimensionless",
        formula="Re = V × L / ν",
        description="Viscous flow regime; typically ~10⁸ for full-scale ships.",
    )


@app.post("/api/v1/wetted-surface-area", response_model=CalculationResult, tags=["calculations"])
def api_wetted_surface(payload: WettedSurfaceInput) -> CalculationResult:
    try:
        value = calculations.wetted_surface_area_mumford(
            payload.length, payload.draught, payload.volume
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _wrap(
        name="Wetted Surface Area (Mumford)",
        value=value,
        unit="m²",
        formula="S ≈ 1.7 × L × T + ∇ / T",
        description="Skin area of the hull below the waterline (Mumford approximation).",
    )


@app.post("/api/v1/midship-coefficient", response_model=CalculationResult, tags=["calculations"])
def api_midship(payload: MidshipInput) -> CalculationResult:
    try:
        value = calculations.midship_section_coefficient(
            payload.midship_area, payload.beam, payload.draught
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _wrap(
        name="Midship Section Coefficient (Cm)",
        value=value,
        unit="dimensionless",
        formula="Cm = Am / (B × T)",
        description="Fullness of the midship cross-section below the waterline.",
    )
