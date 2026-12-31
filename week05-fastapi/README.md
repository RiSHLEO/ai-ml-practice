# House Price API

An API that predicts house sale prices. It serves the scikit-learn pipeline I built for Kaggle's House Prices competition (public score 0.149).

## What it does

- `POST /predict` takes seven details about a house and returns a price in USD
- `GET /health` checks that the app is running
- Pydantic rejects impossible values, such as a quality of 50 out of 10
- Neighborhoods the model has never seen return a clear 400 error

## Run it with Docker

```bash
docker build -t house-api .
docker run -p 8000:8000 house-api
```

Then open http://127.0.0.1:8000/docs

## Run the tests

```bash
pip install -r requirements.txt pytest
pytest
```

## Built with

Python, FastAPI, Pydantic, scikit-learn, joblib, pytest and Docker