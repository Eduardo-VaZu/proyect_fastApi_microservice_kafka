import logging
from app.configs.env_config import env_config
from app.exceptions.domain_exceptions import ProductNotFoundError
from app.configs.database_config import Base
from contextlib import asynccontextmanager
from logging import basicConfig, getLogger
from fastapi import FastAPI
from app.routers.product_router import router as product_router
from app.configs.database_config import engine


basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = getLogger("Product_service")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up product service")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    logger.info("Shutting down product service")
    await engine.dispose()


app = FastAPI(
    title="Products Service",
    description="Microservicio de productos",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)


@app.exception_handler(ProductNotFoundError)
async def product_not_found_handler(request: Request, exc: ProductNotFoundError):

    logger.warning(f"Operación fallida: {exc.message}")

    return JSONResponse(
        status_code=404,
        content={
            "error": "Not Found",
            "message": exc.message,
            "details": {"product_id": exc.product_id},
            "timestamp": datetime.now().isoformat(),
        },
    )


app.include_router(product_router, prefix="/api", tags=["products"])


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=env_config.app_host,
        port=env_config.app_port,
        reload=True,
        log_level="info",
    )
