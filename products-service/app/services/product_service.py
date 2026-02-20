from app.schemas.product_schemas import ProductCreate, ProductUpdate, ProductResponse
from abc import ABC, abstractmethod
from typing import Optional, List


class ProductService(ABC):

    @abstractmethod
    async def create_product(self, product: ProductCreate) -> ProductResponse:
        pass

    @abstractmethod
    async def get_all_products(self) -> List[ProductResponse]:
        pass

    @abstractmethod
    async def get_product_by_id(self, product_id: int) -> ProductResponse:
        pass

    @abstractmethod
    async def update_product(
        self, product_id: int, product: ProductUpdate
    ) -> ProductResponse:
        pass

    @abstractmethod
    async def delete_product(self, product_id: int) -> bool:
        pass
