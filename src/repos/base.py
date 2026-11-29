from sqlalchemy import Select, tuple_
import sqlalchemy as sa
from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from models.base import Base
from schemas.pagination import PaginationParams


class BaseRepo:
    def __init__(self, session: AsyncSession):
        self.session = session
    async def create[T: Base](self, entity: T) -> T:
        return await self.save(entity)

    async def save[T: Base](self, entity: T) -> T:
        self.session.add(entity)
        await self.session.flush()
        return entity

    async def paginate[T](self, stmt: Select, params: PaginationParams) -> list[T]:
        model = stmt.column_descriptions[0]['entity']
        if params.last_created_at and params.last_id:
            stmt = stmt.where(
                tuple_(model.created_at, model.id)
                < tuple_(params.last_created_at, params.last_id)
            )
        stmt = stmt.order_by(model.created_at.desc(), model.id.desc()).limit(params.size + 1)
        return list((await self.session.execute(stmt)).scalars().all())

    async def lock(self, model: type[Base], entity_id: UUID) -> None:
        await self.session.execute(
            sa.select(
                sa.func.pg_advisory_xact_lock(
                    sa.func.hashtext(model.__tablename__),
                    sa.func.hashtext(str(entity_id)),
                )
            )
        )