from fastapi import Depends
from fastapi import APIRouter, status
from app.services.product_service import ProductService
from app.dependencies.dependencies_config import get_product_service
from app.schemas.product_schemas import ProductCreate, ProductResponse, ProductUpdate
from typing import List

router = APIRouter(
    prefix="/products",
    tags=["products"],
)


@router.post("/", response_model=ProductResponse)
async def create_product(
    product: ProductCreate, service: ProductService = Depends(get_product_service)
):
    return await service.create_product(product)


@router.get("/", response_model=List[ProductResponse])
async def get_all_products(service: ProductService = Depends(get_product_service)):
    return await service.get_all_products()


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int, service: ProductService = Depends(get_product_service)
):
    return await service.get_product_by_id(product_id)


@router.patch("/{product_id}", response_model=ProductResponse)
async def update_product(
    product_id: int,
    product: ProductUpdate,
    service: ProductService = Depends(get_product_service),
):
    return await service.update_product(product_id, product)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int, service: ProductService = Depends(get_product_service)
):
    await service.delete_product(product_id)
    return None
