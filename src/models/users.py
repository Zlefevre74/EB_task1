import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date

from .base import Base


class UserModel(Base):
    __tablename__ = 'users'
    __table_args__ = (
        sa.Index('ix_users_created', sa.desc('created_at'), sa.desc('id')),
        )
    username: Mapped[str] = mapped_column(sa.String())
    email: Mapped[str] = mapped_column(sa.String())
    birth_date: Mapped[date] = mapped_column(sa.Date())
    is_locked: Mapped[bool] = mapped_column(sa.Boolean(), server_default=sa.false())
    orders: Mapped[list['OrderModel']] = relationship(back_populates='user')

