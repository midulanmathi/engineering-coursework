"""Ideal resistive termination, lossless line, step input at t=0."""
from math import isclose


def echoes(vs, zs, z0, zl, length, velocity, count=8):
    """Return (arrival seconds, voltage change) at the source end."""
    gs = (zs-z0)/(zs+z0)
    gl = (zl-z0)/(zl+z0)
    launch = vs*z0/(zs+z0)
    bounce = launch*gl*(1+gs)
    delay = 2*length/velocity
    return [(0.0, launch)] + [(n*delay, bounce*(gs*gl)**(n-1))
                               for n in range(1, count+1)]


def recover(vs, zs, z0, velocity, launch, first_echo):
    time, step = first_echo
    gl = step/(launch*2*zs/(zs+z0))
    return velocity*time/2, z0*(1+gl)/(1-gl)


def run():
    vs, zs, z0, velocity = 1.0, 75.0, 50.0, 2e8
    for length in (0.3, 1.5):
        for zl in (25.0, 50.0, 100.0):
            event = echoes(vs, zs, z0, zl, length, velocity, count=16)
            assert isclose(sum(dv for _, dv in event), vs*zl/(zs+zl), abs_tol=1e-12)
            if zl == z0:
                assert all(dv == 0.0 for _, dv in event[1:])
                continue
            assert (event[1][1] > 0) == (zl > z0)
            distance, load = recover(vs, zs, z0, velocity, event[0][1], event[1])
            assert isclose(distance, length) and isclose(load, zl)
            print(f'{event[1][0]*1e9:4.1f} ns, {event[1][1]:+.3f} V -> {distance:.2f} m, {load:.1f} ohm')
    print('PASS: first-echo sign, distance and impedance; matched load and DC limit')


if __name__ == '__main__':
    run()
