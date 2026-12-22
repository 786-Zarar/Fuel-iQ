from fastapi import FastAPI

from backend.app.routers.trips import router as trips_router

app = FastAPI(title="Fuel-iQ API", version="0.1.0")


@app.get("/health")
def health_check():
    return {"status": "healthy", "project": "Fuel-iQ"}


app.include_router(trips_router)
