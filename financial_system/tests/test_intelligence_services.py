import unittest

from apps.intelligence.services import detect_outliers, forecast_next_value


class IntelligenceServiceTests(unittest.TestCase):
    def test_forecast_uses_average_growth(self):
        prediction = forecast_next_value([100, 120, 150])
        self.assertGreater(prediction, 150)

    def test_forecast_with_no_history_is_zero(self):
        self.assertEqual(forecast_next_value([]), 0.0)

    def test_detect_outliers_returns_high_spike(self):
        outliers = detect_outliers([10, 12, 11, 9, 200], z_threshold=1.9)
        self.assertIn(200, outliers)


if __name__ == "__main__":
    unittest.main()
