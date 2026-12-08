import unittest

from schmitt import SchmittTrigger


class SchmittTriggerTests(unittest.TestCase):
    def setUp(self):
        self.trigger = SchmittTrigger(beta=0.2, v_reference=1.0, v_low=-8.0, v_high=12.0)

    def test_analytical_thresholds_and_gap(self):
        self.assertAlmostEqual(self.trigger.rising_threshold, 3.25)
        self.assertAlmostEqual(self.trigger.falling_threshold, -1.75)
        self.assertAlmostEqual(self.trigger.hysteresis_width, 5.0)

    def test_asymmetric_output_levels_set_distinct_thresholds(self):
        other = SchmittTrigger(beta=0.25, v_reference=0.0, v_low=-4.0, v_high=8.0)
        self.assertAlmostEqual(other.rising_threshold, 4.0 / 3.0)
        self.assertAlmostEqual(other.falling_threshold, -8.0 / 3.0)
        self.assertAlmostEqual(other.hysteresis_width, 4.0)

    def test_sweep_has_memory_inside_hysteresis_band(self):
        inputs = [-2.0, 4.0, 2.0, 0.0, -2.0]
        self.assertEqual(self.trigger.sweep(inputs), [-8.0, 12.0, 12.0, 12.0, -8.0])

    def test_starting_state_can_be_selected_inside_band(self):
        self.assertEqual(self.trigger.sweep([0.0], initial_high=True), [12.0])
        self.assertEqual(self.trigger.sweep([0.0]), [-8.0])

    def test_threshold_equality_keeps_state(self):
        self.assertEqual(self.trigger.sweep([3.25, 3.2501]), [-8.0, 12.0])
        self.assertEqual(self.trigger.sweep([-1.75, -1.7501], initial_high=True), [12.0, -8.0])

    def test_invalid_parameters_are_rejected(self):
        for beta in (0.0, 1.0, -0.1):
            with self.subTest(beta=beta), self.assertRaises(ValueError):
                SchmittTrigger(beta, 0.0, -1.0, 1.0)
        with self.assertRaises(ValueError):
            SchmittTrigger(0.2, 0.0, 1.0, -1.0)


if __name__ == "__main__":
    unittest.main()
