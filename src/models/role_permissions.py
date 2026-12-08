import sqlalchemy as sa
from .base import Base

role_permissions = sa.Table(
    'role_permissions',
    Base.metadata,
    sa.Column('role_id',  sa.ForeignKey('roles.id'), primary_key=True),
    sa.Column('permission_id', sa.ForeignKey('permissions.id'), primary_key=True),
)

