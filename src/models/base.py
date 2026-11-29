import sqlalchemy as sa
from sqlalchemy.orm import DeclarativeMeta, Mapped, declarative_base, mapped_column
import enum
from datetime import datetime

def _values(e: type[enum.Enum]) -> list[str]:
    return [m.value for m in e]

metadata = sa.MetaData()

class BaseServiceModel:
    """Базовый класс для таблиц сервиса."""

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

    @classmethod
    def on_conflict_constraint(cls) -> tuple | None:
        return None


Base: DeclarativeMeta = declarative_base(metadata=metadata, cls=BaseServiceModel)