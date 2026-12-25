
import fastapi
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from income_infer import load_model, predict

app = fastapi.FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static directory
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

# Serve frontend
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def serve_frontend():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/predict")
def read_root(
    weight: float,
    agegap: float,
    gender: float,
    education: float,
    work_ref: float,
    total_hour: float,
    immigrant: float,
    marital_status: float,
    province: float
):
    loaded_model = load_model("income_model.pkl")

    result = predict(
        loaded_model,
        weight,
        agegap,
        gender,
        education,
        work_ref,
        total_hour,
        immigrant,
        marital_status,
        province
    )

    return {"predicted_income": f"{result:.2f}"}
