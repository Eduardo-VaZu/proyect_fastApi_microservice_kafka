from app.exceptions.domain_exceptions import (
    ProductNotFoundError,
    InvalidProductDataError,
)
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService
from app.entities.product_entity import ProductEntity
from app.schemas.product_schemas import ProductCreate, ProductResponse, ProductUpdate
from typing import Optional, List


class ProductServiceImpl(ProductService):
    def __init__(self, product_repository: ProductRepository):
        self._product_repository = product_repository

    async def create_product(self, product: ProductCreate) -> ProductResponse:
        entity = ProductEntity(product.name, product.price)
        saved_entity = await self._product_repository.save(entity)
        return ProductResponse.model_validate(saved_entity)

    async def get_all_products(self) -> List[ProductResponse]:
        entities = await self._product_repository.get_all()
        return [ProductResponse.model_validate(entity) for entity in entities]

    async def get_product_by_id(self, product_id: int) -> ProductResponse:
        entity = await self._product_repository.get_by_id(product_id)
        if not entity:
            raise ProductNotFoundError(product_id)
        return ProductResponse.model_validate(entity)

    async def update_product(
        self, product_id: int, product: ProductUpdate
    ) -> ProductResponse:
        update_data = product.model_dump(exclude_unset=True)

        if not update_data:
            entity = await self._product_repository.get_by_id(product_id)
            if not entity:
                raise ProductNotFoundError(product_id)
            return ProductResponse.model_validate(entity)

        upadte_entity = await self._product_repository.update(product_id, update_data)

        if not upadte_entity:
            raise ProductNotFoundError(product_id)

        return ProductResponse.model_validate(upadte_entity)

    async def delete_product(self, product_id: int) -> bool:
        entity = await self._product_repository.get_by_id(product_id)
        if not entity:
            raise ProductNotFoundError(product_id)
        return await self._product_repository.delete(product_id)
