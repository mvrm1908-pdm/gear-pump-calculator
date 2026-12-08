import math
from dataclasses import dataclass

from geometry import displacement_accurate


@dataclass
class OperatingPoint:
    displacement: float    # V   in cm³/rev
    speed: float           # n   in rpm
    pressure: float        # Δp  in bar
    eta_v: float = 0.93    # volumetric efficiency (losses through leakage)
    eta_hm: float = 0.85   # hydraulic-mechanical efficiency (friction losses)


def theoretical_flow(op):
    """Flow without leakage in L/min."""
    return op.displacement * op.speed / 1000


def actual_flow(op):
    """Real flow in L/min, after leakage losses."""
    return theoretical_flow(op) * op.eta_v


def drive_torque(op):
    """Torque the motor must deliver in Nm."""
    return op.displacement * op.pressure / (20 * math.pi * op.eta_hm)


def drive_power(op):
    """Power going in at the shaft in kW (torque x angular speed)."""
    omega = 2 * math.pi * op.speed / 60
    return drive_torque(op) * omega / 1000


def hydraulic_power(op):
    """Power coming out as pressurised flow in kW."""
    return actual_flow(op) * op.pressure / 600


def total_efficiency(op):
    return hydraulic_power(op) / drive_power(op)


if __name__ == "__main__":
    v = displacement_accurate(m=2.5, z=12, b=20)
    op = OperatingPoint(displacement=v, speed=1500, pressure=200)
    print(op)
    print(f"Theoretical flow: {theoretical_flow(op):6.2f} L/min")
    print(f"Actual flow:      {actual_flow(op):6.2f} L/min")
    print(f"Drive torque:     {drive_torque(op):6.2f} Nm")
    print(f"Drive power:      {drive_power(op):6.2f} kW")
    print(f"Hydraulic power:  {hydraulic_power(op):6.2f} kW")
    print(f"Total efficiency: {total_efficiency(op):6.1%}")