from sqlalchemy.orm import Mapped, relationship, mapped_column
import sqlalchemy as sa
from uuid import UUID, uuid4

from .base import Base
from .role_permissions import role_permissions


class RoleModel(Base):
    __tablename__ = 'roles'
    __table_args__ = (
        sa.Index('ix_roles_created', sa.desc('created_at'), sa.desc('id')),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(sa.String())
    description: Mapped[str] = mapped_column(sa.String())
    priority: Mapped[int] = mapped_column(sa.Integer())

    permissions: Mapped[list['PermissionModel']] = relationship(
        secondary=role_permissions, back_populates='roles'
    )