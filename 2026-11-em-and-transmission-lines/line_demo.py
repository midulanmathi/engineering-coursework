"""Lossless transmission-line follow-up; standard library only."""
from cmath import exp, phase
from math import cos, degrees, isclose, pi, sin


def load_voltage(f, *, source_v, source_z, load_z, line_z, length, velocity):
    """Return the load phasor for a real, positive termination and source impedance."""
    angle = 2 * pi * f * length / velocity
    a = 1 + source_z / load_z
    b = line_z / load_z + source_z / line_z
    return source_v / (a * cos(angle) + 1j * b * sin(angle))


def via_reflections(f, *, source_v, source_z, load_z, line_z, length, velocity):
    """Independent check: sum repeated round trips of the incident wave."""
    travel = exp(-2j * pi * f * length / velocity)
    gamma_s = (source_z - line_z) / (source_z + line_z)
    gamma_l = (load_z - line_z) / (load_z + line_z)
    incident = source_v * line_z / (source_z + line_z)
    return incident * travel * (1 + gamma_l) / (1 - gamma_s * gamma_l * travel**2)


def run():
    line = dict(source_v=1.0, source_z=75.0, load_z=100.0, line_z=50.0,
                length=1.5, velocity=2.0e8)
    assert isclose(load_voltage(0, **line).real, 100 / 175)
    matched = dict(line, load_z=line['line_z'])
    for mhz in range(151):
        f = mhz * 1.0e6
        assert abs(load_voltage(f, **line) - via_reflections(f, **line)) < 1e-12
        assert isclose(abs(load_voltage(f, **matched)), 50 / 125, abs_tol=1e-12)
    print('MHz, RMS ratio (V/V), load phase (deg)')
    for mhz in (0, 20, 40, 60, 80, 100, 120, 140):
        voltage = load_voltage(mhz * 1.0e6, **line)
        print(f'{mhz:3}, {abs(voltage):.4f}, {degrees(phase(voltage)):+.2f}')
    print('PASS: two models agree at 151 frequencies; matched-load magnitude stays flat')


if __name__ == '__main__':
    run()
