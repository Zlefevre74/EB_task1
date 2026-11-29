from sqlalchemy.orm import Mapped, relationship, mapped_column
import sqlalchemy as sa
from uuid import UUID, uuid4

from .base import Base, _values
from .role_permissions import role_permissions
from enums.access import PermissionLevel

class PermissionModel(Base):
    __tablename__ = 'permissions'

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    code: Mapped[str] = mapped_column(sa.String())
    description: Mapped[str] = mapped_column(sa.String())
    level: Mapped[PermissionLevel] = mapped_column(sa.Enum(PermissionLevel, name="permission_level", values_callable=_values))
    roles: Mapped[list['RoleModel']] = relationship(
        secondary=role_permissions, back_populates='permissions'
    )