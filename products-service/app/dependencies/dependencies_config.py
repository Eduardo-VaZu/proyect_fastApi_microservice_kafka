from fastapi import Depends
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from app.configs.database_config import AsyncSessionLocal
from app.services.product_service import ProductService
from app.services.impl.product_service_impl import ProductServiceImpl
from app.repositories.impl.product_repository_impl import ProductRepositoryImpl


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    try:
        async with AsyncSessionLocal() as session:
            yield session
    except Exception as e:
        await session.rollback()
        raise e
    finally:
        await session.close()


def get_product_service(db: AsyncSession = Depends(get_db)) -> ProductService:
    repository = ProductRepositoryImpl(db)
    return ProductServiceImpl(repository)
