import csv
import math
import tempfile
import unittest
from pathlib import Path

import actuator_study as study


class GeometryTests(unittest.TestCase):
    def test_anchor_at_hinge_gives_constant_length_and_zero_moment_arm(self):
        radius = 1.7
        for deg in (0, 19, 90, 173):
            length, derivative = study.state(math.radians(deg), radius, 0.0, 0.0)
            self.assertAlmostEqual(length, radius, places=12)
            self.assertAlmostEqual(derivative, 0.0, places=12)

    def test_actuator_collinear_with_ramp_has_zero_moment_arm(self):
        # At theta=0 both pins lie on the ramp axis, so the force line crosses hinge.
        length, derivative = study.state(0.0, 1.0, 2.0, 0.0)
        self.assertAlmostEqual(length, 1.0)
        self.assertAlmostEqual(derivative, 0.0, places=12)

    def test_derivative_matches_finite_difference(self):
        theta, radius, ax, ay = math.radians(31), 1.25, 0.3, -0.6
        length, derivative = study.state(theta, radius, ax, ay)
        eps = 1e-6
        lp = study.state(theta + eps, radius, ax, ay)[0]
        lm = study.state(theta - eps, radius, ax, ay)[0]
        self.assertTrue(length > 0)
        self.assertAlmostEqual(derivative, (lp - lm) / (2 * eps), places=7)

    def test_sweep_bounds_and_csv_output(self):
        rows = list(study.sweep(0, 10, 3))
        self.assertEqual([row["angle_deg"] for row in rows], [0, 3, 6, 9])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.csv"
            study.write_csv(path, rows)
            with path.open(newline="", encoding="utf-8") as f:
                parsed = list(csv.DictReader(f))
            self.assertEqual(len(parsed), len(rows))
            self.assertIn("dL_dtheta_m_per_rad", parsed[0])

    def test_invalid_sweep_rejected(self):
        with self.assertRaises(ValueError):
            list(study.sweep(10, 0, 1))
        with self.assertRaises(ValueError):
            list(study.sweep(0, 10, 0))

    def test_coincident_actuator_pins_rejected(self):
        with self.assertRaises(ValueError):
            study.state(0.0, 1.0, 1.0, 0.0)


if __name__ == "__main__":
    unittest.main()
