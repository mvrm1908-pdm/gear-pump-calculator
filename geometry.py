import math


def displacement_simple(m, z, b):
    """Displacement in cm³/rev. m and b in mm."""
    v_mm3 = 2 * math.pi * m**2 * z * b
    return v_mm3 / 1000


def displacement_accurate(m, z, b, alpha_deg=20):
    """Displacement in cm³/rev, with tooth geometry. alpha = pressure angle in degrees."""
    alpha = math.radians(alpha_deg)
    v_mm3 = 2 * math.pi * m**2 * b * (z + 1 - math.pi**2 * math.cos(alpha)**2 / 12)
    return v_mm3 / 1000


if __name__ == "__main__":
    m, z, b = 2.5, 12, 20
    print(f"Simple:   {displacement_simple(m, z, b):.2f} cm³/rev")
    print(f"Accurate: {displacement_accurate(m, z, b):.2f} cm³/rev")