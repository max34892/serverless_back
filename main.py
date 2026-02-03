from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from Controller.number_controller import router
from Controller.Largest_Element_in_Array_controller import router as array_router
from Controller.array_search_controller import router as betichod_router
from Controller.min_max_controller import router as min_max_router
from Controller.array_sum_controller import router as array_sum
from Controller.string_reversal_controller import router as reverse

import uvicorn

app = FastAPI(title="DSA Solver API")

from datetime import datetime

@app.get("/")
def root():
    return {
        "status": "ok",
        "message": "DSA Solver API is running",
        "timestamp": datetime.utcnow()
    }


@app.get("/health")
def health_check():
    return {
        "service": "DSA Solver API",
        "status": "healthy"
    }

@app.on_event("startup")
def startup_event():
    print("🚀 DSA Solver API started successfully")


# 🔥 CORS – ALLOW ALL (DEV ONLY)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],       # allow all origins
    allow_credentials=True,
    allow_methods=["*"],       # allow all HTTP methods
    allow_headers=["*"],       # allow all headers
)

# Routers
app.include_router(router)
app.include_router(array_router)
app.include_router(betichod_router)
app.include_router(min_max_router)
app.include_router(array_sum)
app.include_router(reverse)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
