# Laptop Price Predictor

A machine learning portfolio project with an interactive Streamlit application that estimates laptop prices from hardware and software specifications.

## Project overview

Laptop prices vary widely with brand, processor, memory, storage, display, and other specifications. This project demonstrates how a regression model can turn those features into an estimated price and expose its predictions through a simple web interface.

## Application

![Laptop price predictor interface](https://user-images.githubusercontent.com/125111330/236100300-e9e4527f-0acc-4bd1-bced-c4fa3a41bfbd.png)

[Watch the original project demo](./LAPTOP%20PRICE%20PREDICTOR%20HEBAH%20%20%281%29.mp4)

## Features

- Interactive input for brand, laptop type, RAM, operating system, weight, touchscreen, and IPS display.
- Processor, GPU, storage, screen size, and resolution inputs.
- Pixels-per-inch (PPI) calculation from the selected display dimensions.
- Price inference using a previously saved machine learning pipeline.
- Estimated USD price using the original application's fixed conversion factor.

## Technology stack

Python • Streamlit • NumPy • pandas • scikit-learn

## Repository structure

```text
.
├── app.py            # Streamlit interface
├── prediction.py     # Feature engineering and model inference
├── tests/            # Unit, saved-model and interface tests
├── laptop_data.csv   # Laptop specifications dataset
├── df.pkl            # Saved data used to populate dropdowns
├── pipe.pkl          # Previously trained model pipeline
├── requirements.txt  # Compatible model and application dependencies
├── Procfile          # Original Heroku startup configuration
└── setup.sh          # Original Streamlit deployment configuration
```

## How to run locally

The repository contains an existing serialized model from the original project. Use Python 3.10 (the version used by the automated workflow) and install the compatible dependencies:

```bash
git clone https://github.com/hebahahmad/laptop-price-prediction-hebah.git
cd laptop-price-prediction-hebah
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install the dependencies and start the application:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL displayed by Streamlit.

Only load serialized pickle files from a trusted source. The original numerical and scikit-learn dependency versions are retained for compatibility with the saved model. Streamlit has been updated to support the interface tests.

## Testing

```bash
python -m unittest discover -s tests -v
```

The [GitHub Actions workflow](https://github.com/hebahahmad/laptop-price-prediction-hebah/actions/workflows/python-package.yml) checks syntax, display PPI and feature order, input validation, currency conversion, inference with the saved pipeline, and the Streamlit prediction interaction. A passing functional test does not establish model accuracy.

## Machine learning workflow

1. Collect and clean laptop specifications.
2. Explore relationships between features and price.
3. Engineer features, including display PPI.
4. Compare candidate regression models using held-out data.
5. Select and save a preprocessing and prediction pipeline.
6. Build an interactive Streamlit interface.

![Original implementation plan](https://user-images.githubusercontent.com/125111330/236157752-dd4b0590-1d22-4adf-9bfb-5bdc53d1232f.png)

The original training notebook and verified evaluation results are not currently included in this repository. The exact fitted algorithm, data provenance, training split, and performance metrics should be documented after reproducing training.

## Limitations and next steps

- [ ] Document the original dataset source and license.
- [ ] Add a reproducible training notebook or script.
- [ ] Compare regression models using MAE, RMSE, and R² on a held-out test set.
- [ ] Document the target price currency and replace the fixed conversion with a clearly defined approach.
- [x] Add automated tests for feature calculations and prediction inputs.
- [ ] Publish a working live demo.
- [ ] Record model limitations and the impact of changing laptop prices over time.

The project is an educational demonstration, not a real-time retail quotation tool. The old Heroku deployment has not been verified.

## Author

Hebah Ahmad • Data Science portfolio project
