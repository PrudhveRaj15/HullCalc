"""Unit tests for the pure calculation functions.

Reference numeric values come from worked examples in Rawson & Tupper
`Basic Ship Theory` and standard naval-arch coursework.
"""

from __future__ import annotations

from math import isclose

import pytest

from app import calculations


class TestBlockCoefficient:
    def test_typical_container_ship(self) -> None:
        """Container ship: Cb ~ 0.65"""
        cb = calculations.block_coefficient(volume=12480, length=120, beam=20, draught=8)
        assert isclose(cb, 0.65, abs_tol=0.001)

    def test_full_hull_bulker(self) -> None:
        """Bulk carrier: Cb ~ 0.83"""
        cb = calculations.block_coefficient(volume=79680, length=200, beam=30, draught=16)
        assert isclose(cb, 0.83, abs_tol=0.001)

    def test_fine_hull_yacht(self) -> None:
        cb = calculations.block_coefficient(volume=30, length=15, beam=4, draught=1.5)
        assert isclose(cb, 30 / (15 * 4 * 1.5), abs_tol=0.001)

    @pytest.mark.parametrize(
        "vol,length,beam,draught",
        [
            (0, 100, 20, 8),
            (100, 0, 20, 8),
            (100, 100, 0, 8),
            (100, 100, 20, 0),
            (-1, 100, 20, 8),
        ],
    )
    def test_rejects_non_positive(
        self, vol: float, length: float, beam: float, draught: float
    ) -> None:
        with pytest.raises(ValueError, match="must be > 0"):
            calculations.block_coefficient(vol, length, beam, draught)

    def test_rejects_cb_over_1(self) -> None:
        with pytest.raises(ValueError, match="Cb > 1.0"):
            calculations.block_coefficient(volume=1000, length=5, beam=5, draught=5)


class TestDisplacement:
    def test_sea_water_default(self) -> None:
        mass = calculations.displacement_mass(volume=10000)
        assert isclose(mass, 10250.0, abs_tol=0.1)

    def test_fresh_water(self) -> None:
        mass = calculations.displacement_mass(volume=10000, water_density=1000)
        assert isclose(mass, 10000.0, abs_tol=0.1)

    def test_rejects_zero_volume(self) -> None:
        with pytest.raises(ValueError, match="must be > 0"):
            calculations.displacement_mass(volume=0)


class TestFroudeNumber:
    def test_container_ship_25_knots(self) -> None:
        """25 knots ≈ 12.86 m/s, L = 200 m → Fn ≈ 0.291"""
        v = 25 * 0.5144
        fn = calculations.froude_number(velocity=v, length=200)
        assert isclose(fn, 0.291, abs_tol=0.001)

    def test_low_speed(self) -> None:
        fn = calculations.froude_number(velocity=1.0, length=100)
        # Fn = 1 / sqrt(9.81 * 100) = 0.03194
        assert isclose(fn, 0.03194, abs_tol=0.0001)

    def test_rejects_zero_velocity(self) -> None:
        with pytest.raises(ValueError, match="must be > 0"):
            calculations.froude_number(velocity=0, length=100)


class TestReynoldsNumber:
    def test_typical_ship(self) -> None:
        """V = 10 m/s, L = 100 m, ν = 1.19e-6 → Re ≈ 8.40e8"""
        re = calculations.reynolds_number(velocity=10, length=100)
        assert isclose(re, 10 * 100 / 1.19e-6, rel_tol=1e-6)

    def test_custom_viscosity(self) -> None:
        re = calculations.reynolds_number(velocity=5, length=50, kinematic_viscosity=1e-6)
        assert isclose(re, 5 * 50 / 1e-6, rel_tol=1e-6)


class TestWettedSurfaceArea:
    def test_container_ship(self) -> None:
        s = calculations.wetted_surface_area_mumford(length=200, draught=10, volume=30000)
        expected = 1.7 * 200 * 10 + 30000 / 10
        assert isclose(s, expected)

    def test_small_vessel(self) -> None:
        s = calculations.wetted_surface_area_mumford(length=20, draught=2, volume=50)
        expected = 1.7 * 20 * 2 + 50 / 2
        assert isclose(s, expected)


class TestMidshipSectionCoefficient:
    def test_full_form(self) -> None:
        cm = calculations.midship_section_coefficient(midship_area=155, beam=20, draught=8)
        assert isclose(cm, 155 / (20 * 8), abs_tol=1e-6)

    def test_rejects_cm_over_1(self) -> None:
        with pytest.raises(ValueError, match="Cm > 1.0"):
            calculations.midship_section_coefficient(midship_area=200, beam=10, draught=10)

    def test_rejects_non_positive(self) -> None:
        with pytest.raises(ValueError, match="must be > 0"):
            calculations.midship_section_coefficient(midship_area=0, beam=10, draught=10)
