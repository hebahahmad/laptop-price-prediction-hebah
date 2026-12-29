"""Unit and integration tests for feature preparation and model inference."""
from dataclasses import replace
import math
import unittest

from prediction import LaptopSpec, build_query, calculate_ppi, load_artifacts, predict_price_usd


EXAMPLE = LaptopSpec(
    company="Apple", laptop_type="Ultrabook", ram_gb=8, weight_kg=1.5,
    touchscreen=False, ips=True, screen_inches=15.6, resolution="1920x1080",
    cpu="Intel Core i5", hdd_gb=0, ssd_gb=256, gpu="Intel", os="Mac",
)


class TestFeatures(unittest.TestCase):
    def test_ppi(self):
        self.assertAlmostEqual(calculate_ppi("1920x1080", 15.6), math.hypot(1920, 1080) / 15.6)

    def test_invalid_display(self):
        for resolution, size in [("invalid", 15), ("0x1080", 15), ("1920x1080", 0), ("1920x1080", float("nan"))]:
            with self.subTest(resolution=resolution, size=size), self.assertRaises(ValueError):
                calculate_ppi(resolution, size)

    def test_feature_order_and_shape(self):
        query = build_query(EXAMPLE)
        self.assertEqual(query.shape, (1, 12))
        self.assertEqual(query[0, 0], "Apple")
        self.assertEqual(query[0, 1], "Ultrabook")
        self.assertEqual(int(query[0, 2]), 8)
        self.assertEqual(float(query[0, 3]), 1.5)
        self.assertEqual(int(query[0, 4]), 0)
        self.assertEqual(int(query[0, 5]), 1)
        self.assertAlmostEqual(float(query[0, 6]), calculate_ppi("1920x1080", 15.6))
        self.assertEqual(query[0, 7], "Intel Core i5")
        self.assertEqual(int(query[0, 8]), 0)
        self.assertEqual(int(query[0, 9]), 256)
        self.assertEqual(query[0, 10], "Intel")
        self.assertEqual(query[0, 11], "Mac")

    def test_invalid_specs(self):
        for spec in [replace(EXAMPLE, weight_kg=0), replace(EXAMPLE, ram_gb=0), replace(EXAMPLE, ssd_gb=-1)]:
            with self.assertRaises(ValueError):
                build_query(spec)

    def test_conversion(self):
        class StubModel:
            def predict(self, query):
                return [math.log(50000.5)]
        self.assertEqual(predict_price_usd(StubModel(), EXAMPLE), 700.0)

    def test_invalid_prediction(self):
        class StubModel:
            def predict(self, query):
                return [float("nan")]
        with self.assertRaises(ValueError):
            predict_price_usd(StubModel(), EXAMPLE)


class TestBundledModel(unittest.TestCase):
    def test_real_saved_pipeline_inference(self):
        pipeline, df = load_artifacts()
        self.assertGreater(len(df), 0)
        first = df.iloc[0]
        spec = replace(EXAMPLE, company=first["Company"], laptop_type=first["TypeName"],
                       ram_gb=int(first["Ram"]), cpu=first["Cpu brand"],
                       gpu=first["Gpu brand"], os=first["os"])
        price = predict_price_usd(pipeline, spec)
        self.assertTrue(math.isfinite(price))
        self.assertGreater(price, 0)


if __name__ == "__main__":
    unittest.main()
