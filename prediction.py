"""Feature preparation and inference for the original laptop price pipeline."""
from dataclasses import dataclass
from pathlib import Path
import math
import pickle
import re

import numpy as np


ARTIFACT_DIR = Path(__file__).resolve().parent
LEGACY_USD_CONVERSION = 0.014


@dataclass(frozen=True)
class LaptopSpec:
    company: str
    laptop_type: str
    ram_gb: int
    weight_kg: float
    touchscreen: bool
    ips: bool
    screen_inches: float
    resolution: str
    cpu: str
    hdd_gb: int
    ssd_gb: int
    gpu: str
    os: str


def calculate_ppi(resolution: str, screen_inches: float) -> float:
    """Calculate display pixels per inch from width, height and diagonal."""
    match = re.fullmatch(r"(\d+)x(\d+)", resolution.strip().lower())
    if not match or not math.isfinite(screen_inches) or screen_inches <= 0:
        raise ValueError("Enter a positive screen size and a resolution such as 1920x1080.")
    width, height = map(int, match.groups())
    if width <= 0 or height <= 0:
        raise ValueError("Screen resolution dimensions must be positive.")
    return math.hypot(width, height) / screen_inches


def build_query(spec: LaptopSpec) -> np.ndarray:
    """Keep the original 12-feature order and representation expected by the saved pipeline."""
    if spec.ram_gb <= 0 or not math.isfinite(spec.weight_kg) or spec.weight_kg <= 0:
        raise ValueError("RAM and laptop weight must be positive.")
    if spec.hdd_gb < 0 or spec.ssd_gb < 0:
        raise ValueError("Storage capacity cannot be negative.")
    ppi = calculate_ppi(spec.resolution, spec.screen_inches)
    # Preserve the original app's mixed-to-string NumPy representation.
    return np.array([
        spec.company, spec.laptop_type, spec.ram_gb, spec.weight_kg,
        int(spec.touchscreen), int(spec.ips), ppi, spec.cpu,
        spec.hdd_gb, spec.ssd_gb, spec.gpu, spec.os,
    ]).reshape(1, 12)


def load_artifacts():
    """Load only the trusted, bundled model and dropdown data from this repository."""
    with (ARTIFACT_DIR / "pipe.pkl").open("rb") as model_file:
        pipeline = pickle.load(model_file)
    with (ARTIFACT_DIR / "df.pkl").open("rb") as data_file:
        dataframe = pickle.load(data_file)
    return pipeline, dataframe


def predict_price_usd(pipeline, spec: LaptopSpec) -> float:
    """Run the original log-price model and legacy currency conversion."""
    log_price = float(pipeline.predict(build_query(spec))[0])
    if not math.isfinite(log_price):
        raise ValueError("The model returned a non-finite estimate.")
    try:
        base_price = math.exp(log_price)
    except OverflowError as error:
        raise ValueError("The model returned an invalid estimate.") from error
    if not math.isfinite(base_price) or base_price <= 0:
        raise ValueError("The model returned an invalid estimate.")
    return round(int(base_price) * LEGACY_USD_CONVERSION, 2)
