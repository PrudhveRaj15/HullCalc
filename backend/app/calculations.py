"""Naval-architecture formulas as pure functions.

All inputs are in SI units. Each function validates its inputs and raises
ValueError when physics requires positive values but zero/negative is given
(or when a bounded coefficient exceeds 1.0).

Kept intentionally independent of FastAPI so these functions can be reused
from a CLI, a Jupyter notebook, or the test suite without any web dependency.
"""

from __future__ import annotations

from math import sqrt

from .constants import (
    GRAVITY,
    SEA_WATER_DENSITY,
    SEA_WATER_KINEMATIC_VISCOSITY,
)


def _require_positive(**values: float) -> None:
    """Raise ValueError if any keyword argument is not strictly positive."""
    for name, value in values.items():
        if value <= 0:
            raise ValueError(f"'{name}' must be > 0 (got {value})")


def block_coefficient(
    volume: float,
    length: float,
    beam: float,
    draught: float,
) -> float:
    """Block coefficient Cb = ∇ / (L × B × T).

    Dimensionless. Typical range 0.4–0.9. Must be ≤ 1.0 by physics
    (displaced volume cannot exceed its bounding box).
    """
    _require_positive(volume=volume, length=length, beam=beam, draught=draught)
    cb = volume / (length * beam * draught)
    if cb > 1.0:
        raise ValueError(
            f"Cb > 1.0 (got {cb:.4f}) — displaced volume exceeds bounding box"
        )
    return cb


def displacement_mass(
    volume: float,
    water_density: float = SEA_WATER_DENSITY,
) -> float:
    """Displacement Δ = ρ × ∇, returned in tonnes (1 t = 1000 kg)."""
    _require_positive(volume=volume, water_density=water_density)
    return water_density * volume / 1000.0


def froude_number(velocity: float, length: float) -> float:
    """Froude number Fn = V / √(g × L). Dimensionless."""
    _require_positive(velocity=velocity, length=length)
    return velocity / sqrt(GRAVITY * length)


def reynolds_number(
    velocity: float,
    length: float,
    kinematic_viscosity: float = SEA_WATER_KINEMATIC_VISCOSITY,
) -> float:
    """Reynolds number Re = V × L / ν. Dimensionless, ~10⁸ for full-scale ships."""
    _require_positive(
        velocity=velocity, length=length, kinematic_viscosity=kinematic_viscosity
    )
    return velocity * length / kinematic_viscosity


def wetted_surface_area_mumford(
    length: float,
    draught: float,
    volume: float,
) -> float:
    """Wetted surface area S ≈ 1.7 × L × T + ∇ / T (Mumford's approximation).

    Returns m². Used to compute frictional resistance.
    """
    _require_positive(length=length, draught=draught, volume=volume)
    return 1.7 * length * draught + volume / draught


def midship_section_coefficient(
    midship_area: float,
    beam: float,
    draught: float,
) -> float:
    """Midship section coefficient Cm = Am / (B × T).

    Dimensionless. Typical range 0.85–0.99. Must be ≤ 1.0 by physics.
    """
    _require_positive(midship_area=midship_area, beam=beam, draught=draught)
    cm = midship_area / (beam * draught)
    if cm > 1.0:
        raise ValueError(
            f"Cm > 1.0 (got {cm:.4f}) — midship area exceeds bounding rectangle"
        )
    return cm
