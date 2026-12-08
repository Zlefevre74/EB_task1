import sqlalchemy as sa
from sqlalchemy.orm import DeclarativeMeta, Mapped, declarative_base, mapped_column
from uuid import UUID, uuid4
import enum
from datetime import datetime

def _values(e: type[enum.Enum]) -> list[str]:
    return [m.value for m in e]

metadata = sa.MetaData()

class BaseServiceModel:
    """Базовый класс для таблиц сервиса."""
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)

    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True),
        server_default=sa.func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime | None] = mapped_column(
        sa.DateTime(timezone=True),
        onupdate=sa.func.now(),
        nullable=True,
    )
    is_deleted: Mapped[bool] = mapped_column(
        sa.Boolean(),
        server_default=sa.false(),
        nullable=False,
    )

Base: DeclarativeMeta = declarative_base(metadata=metadata, cls=BaseServiceModel)