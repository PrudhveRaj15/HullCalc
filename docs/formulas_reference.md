# Naval Architecture Formulas Reference

All units SI. Reference: Rawson & Tupper, *Basic Ship Theory*.

Symbol legend:
- ∇ (nabla) — displaced volume (m³)
- L — length between perpendiculars (m)
- B — beam / breadth (m)
- T — draught (m)
- V — velocity (m/s)
- ρ (rho) — water density (kg/m³) — sea water = 1025, fresh = 1000
- ν (nu) — kinematic viscosity of sea water = 1.19 × 10⁻⁶ m²/s @ 15 °C
- g — acceleration due to gravity = 9.81 m/s²
- Am — midship section area below waterline (m²)

## 1. Block coefficient (Cb)
```
Cb = ∇ / (L × B × T)
```
Dimensionless. How "boxy" the hull is. Typical values:
- Fine yacht: 0.30–0.40
- Container ship: 0.55–0.70
- Tanker / bulk carrier: 0.75–0.85

Must be ≤ 1.0. If your calculation gives > 1.0, you've input a displaced volume larger than the bounding box — physically impossible.

## 2. Displacement (Δ)
```
Δ [tonnes] = ρ × ∇ / 1000
```
Mass of water displaced by the ship = mass of the ship itself (Archimedes' principle).

## 3. Froude number (Fn)
```
Fn = V / √(g × L)
```
Dimensionless. Controls wave-making resistance. Typical operating range: 0.15–0.35 (displacement ships).
Fn > 0.4 → planing regime.

## 4. Reynolds number (Re)
```
Re = V × L / ν
```
Dimensionless. Viscous flow regime. For full-scale ships: ~10⁸–10⁹, indicating turbulent boundary layer.

## 5. Wetted surface area (Mumford's approximation)
```
S ≈ 1.7 × L × T + ∇ / T
```
Skin area of the hull below the waterline (m²). Used to compute frictional resistance.

## 6. Midship section coefficient (Cm)
```
Cm = Am / (B × T)
```
Dimensionless. Fullness of the midship cross-section. Typical values: 0.85–0.99. Must be ≤ 1.0.

## Sanity examples we test against

| Ship type | L (m) | B (m) | T (m) | ∇ (m³) | Cb |
|---|---|---|---|---|---|
| Small container | 120 | 20 | 8 | 12 480 | 0.65 |
| Bulk carrier | 200 | 30 | 16 | 79 680 | 0.83 |
| Yacht | 15 | 4 | 1.5 | 30 | 0.333 |

Container at 25 kt (12.86 m/s), L=200 m → Fn = 0.291.  
Sea water, ∇ = 10 000 m³ → Δ = 10 250 t.
