# Income Predictor

A machine learning income prediction application built with **Python, Scikit-learn, FastAPI, and Docker**.

The application uses a trained regression model to estimate income based on nine input variables and provides a simple web interface for making predictions.

## Features

- Machine Learning regression model.
- Income prediction through a REST API.
- Interactive HTML/CSS/JavaScript frontend.
- FastAPI backend.
- Docker containerization.
- API documentation through Swagger UI.

## Tech Stack

- Python 3.12
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- HTML5 / CSS3 / JavaScript
- Docker

## Project Structure

```text
project1/
│
├── main.py
├── income_infer.py
├── income_model.pkl
├── requirements.txt
├── Dockerfile
│
└── static/
    ├── index.html
    ├── style.css
    └── script.js
```

## Installation & Deployment

### 1. Build Docker Image

```bash
docker build -t income-predictor .
```

### 2. Run Docker Container

```bash
docker run -d --name income-predictor -p 8000:8000 --restart unless-stopped income-predictor
```

## Access the Application

Once the container is running:

| Resource | URL |
|---|---|
| Web Application | http://localhost:8000/ |
| API Documentation | http://localhost:8000/docs |
| Prediction Endpoint | http://localhost:8000/predict |

## Prediction Inputs

The model accepts nine numerical inputs:

1. Weight
2. Age Gap
3. Gender
4. Education
5. Work Reference
6. Total Hours
7. Immigrant Status
8. Marital Status
9. Province
