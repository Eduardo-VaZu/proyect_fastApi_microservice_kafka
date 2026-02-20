from app.repositories.product_repository import ProductRepository
from app.entities.product_entity import ProductEntity
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession


class ProductRepositoryImpl(ProductRepository):

    def __init__(self, db: AsyncSession):
        self._db = db

    async def save(self, entity: ProductEntity) -> ProductEntity:
        self._db.add(entity)
        await self._db.flush()
        await self._db.refresh(entity)
        return entity

    async def get_by_id(self, id: int) -> Optional[ProductEntity]:
        stmt = select(ProductEntity).where(ProductEntity.id == id)
        result = await self._db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_all(self) -> List[ProductEntity]:
        stmt = select(ProductEntity)
        result = await self._db.execute(stmt)
        return list(result.scalars().all())

    async def update(self, id: int, entity: Dict[str, Any]) -> Optional[ProductEntity]:

        existing_entity = await self.get_by_id(id)

        if existing_entity:

            for key, value in entity.items():
                setattr(existing_entity, key, value)

            await self._db.flush()
            await self._db.refresh(existing_entity)

        return existing_entity

    async def delete(self, id: int) -> bool:
        stmt = delete(ProductEntity).where(ProductEntity.id == id)
        result = await self._db.execute(stmt)
        await self._db.flush()
        return result.rowcount > 0
