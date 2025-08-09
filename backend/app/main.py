from fastapi import FastAPI

from .api.products import router as products_router
from .api.analyze import router as analyze_router


app = FastAPI(title="MarketSnap API")
app.include_router(products_router)
app.include_router(analyze_router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


