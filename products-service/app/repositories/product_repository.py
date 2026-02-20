from app.entities.product_entity import ProductEntity
from abc import ABC, abstractmethod
from typing import Optional, List, Dict, Any


class ProductRepository(ABC):
    @abstractmethod
    async def save(self, product: ProductEntity) -> ProductEntity:
        pass

    @abstractmethod
    async def get_by_id(self, id: int) -> Optional[ProductEntity]:
        pass

    @abstractmethod
    async def get_all(self) -> List[ProductEntity]:
        pass

    @abstractmethod
    async def update(self, id: int, product: Dict[str, Any]) -> Optional[ProductEntity]:
        pass

    @abstractmethod
    async def delete(self, id: int) -> bool:
        pass
