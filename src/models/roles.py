from sqlalchemy.orm import Mapped, relationship, mapped_column
import sqlalchemy as sa

from .base import Base
from .role_permissions import role_permissions


class RoleModel(Base):
    __tablename__ = 'roles'
    name: Mapped[str] = mapped_column(sa.String())
    description: Mapped[str] = mapped_column(sa.String())
    priority: Mapped[int] = mapped_column(sa.Integer())

    permissions: Mapped[list['PermissionModel']] = relationship(
        secondary=role_permissions, back_populates='roles'
    )