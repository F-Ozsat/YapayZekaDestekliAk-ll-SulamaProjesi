from fastapi import FastAPI
from pydantic import BaseModel
import _tahmin_et


app = FastAPI()

@app.get("/gunluk_su_tahmini")
def gunluk_su_tahmini():
    su_ihtiyaci = _tahmin_et.tahmin_et()
    return su_ihtiyaci



#python -m uvicorn _api:app --reload 
#python -m uvicorn _api:app --host 0.0.0.0 --port 8000