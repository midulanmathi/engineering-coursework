#!/usr/bin/env python3
"""Planar hinged-ramp / linear-actuator geometry sweep (stdlib only)."""

import argparse
import csv
import math
from pathlib import Path


def state(theta_rad, attachment_radius, anchor_x, anchor_y):
    """Return actuator length and signed d(length)/d(theta), in metres and m/rad."""
    px = attachment_radius * math.cos(theta_rad)
    py = attachment_radius * math.sin(theta_rad)
    dx, dy = px - anchor_x, py - anchor_y
    length = math.hypot(dx, dy)
    if length == 0:
        raise ValueError("actuator endpoints coincide; direction is undefined")
    # dP/dtheta = (-r sin(theta), r cos(theta)); dL/dtheta = u dot dP/dtheta
    derivative = (dx * (-attachment_radius * math.sin(theta_rad))
                  + dy * (attachment_radius * math.cos(theta_rad))) / length
    return length, derivative


def sweep(start_deg=0.0, stop_deg=70.0, step_deg=2.0,
          attachment_radius=1.0, anchor_x=0.35, anchor_y=-0.35):
    """Yield angle, length, and signed actuator moment arm for inclusive bounds."""
    if step_deg <= 0 or stop_deg < start_deg:
        raise ValueError("require positive step and stop_deg >= start_deg")
    n = int(math.floor((stop_deg - start_deg) / step_deg + 1e-10))
    for i in range(n + 1):
        angle = start_deg + i * step_deg
        length, derivative = state(math.radians(angle), attachment_radius,
                                   anchor_x, anchor_y)
        yield {"angle_deg": angle, "actuator_length": length,
               "dL_dtheta_m_per_rad": derivative,
               "abs_moment_arm_m": abs(derivative)}


def write_csv(path, rows):
    fields = ["angle_deg", "actuator_length", "dL_dtheta_m_per_rad", "abs_moment_arm_m"]
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def write_svg(path, rows):
    """Plot signed dL/dtheta against ramp angle as a compact standalone SVG."""
    width, height = 760, 420
    left, right, top, bottom = 72, 24, 52, 56
    vals = [r["dL_dtheta_m_per_rad"] for r in rows]
    lo, hi = min(vals), max(vals)
    if math.isclose(lo, hi):
        lo, hi = lo - 0.1, hi + 0.1
    pad = (hi - lo) * 0.08
    lo, hi = lo - pad, hi + pad
    amin, amax = rows[0]["angle_deg"], rows[-1]["angle_deg"]
    if math.isclose(amin, amax):
        amax = amin + 1
    x = lambda a: left + (a - amin) / (amax - amin) * (width - left - right)
    y = lambda v: top + (hi - v) / (hi - lo) * (height - top - bottom)
    points = " ".join(f"{x(r['angle_deg']):.1f},{y(r['dL_dtheta_m_per_rad']):.1f}" for r in rows)
    zero = f'<line x1="{left}" y1="{y(0):.1f}" x2="{width-right}" y2="{y(0):.1f}" stroke="#888" stroke-dasharray="5 4"/>' if lo <= 0 <= hi else ""
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" fill="white"/>
<text x="{width/2}" y="28" text-anchor="middle" font-family="sans-serif" font-size="18">Hinged ramp actuator geometry</text>
<line x1="{left}" y1="{top}" x2="{left}" y2="{height-bottom}" stroke="#222"/><line x1="{left}" y1="{height-bottom}" x2="{width-right}" y2="{height-bottom}" stroke="#222"/>
{zero}<polyline points="{points}" fill="none" stroke="#1769aa" stroke-width="3"/>
<text x="{width/2}" y="{height-14}" text-anchor="middle" font-family="sans-serif" font-size="14">ramp angle (degrees)</text>
<text transform="translate(20 {height/2}) rotate(-90)" text-anchor="middle" font-family="sans-serif" font-size="14">signed dL/dtheta (m/rad)</text>
<text x="{left}" y="{height-bottom+20}" font-family="sans-serif" font-size="12">{amin:g}</text><text x="{width-right}" y="{height-bottom+20}" text-anchor="end" font-family="sans-serif" font-size="12">{rows[-1]['angle_deg']:g}</text>
</svg>'''
    Path(path).write_text(svg, encoding="utf-8")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv", default="actuator_sweep.csv", help="output CSV path")
    p.add_argument("--svg", default="actuator_sweep.svg", help="output SVG path")
    p.add_argument("--start-deg", type=float, default=0.0)
    p.add_argument("--stop-deg", type=float, default=70.0)
    p.add_argument("--step-deg", type=float, default=2.0)
    p.add_argument("--radius", type=float, default=1.0, help="hinge-to-ramp actuator pin (m)")
    p.add_argument("--anchor-x", type=float, default=0.35, help="fixed base pin x (m)")
    p.add_argument("--anchor-y", type=float, default=-0.35, help="fixed base pin y (m)")
    a = p.parse_args()
    rows = list(sweep(a.start_deg, a.stop_deg, a.step_deg, a.radius, a.anchor_x, a.anchor_y))
    write_csv(a.csv, rows)
    write_svg(a.svg, rows)
    print(f"wrote {len(rows)} poses to {a.csv} and {a.svg}")


if __name__ == "__main__":
    main()
