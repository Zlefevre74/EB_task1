from sqlalchemy.orm import mapped_column, Mapped, relationship
from uuid import UUID, uuid4
from datetime import date
from .base import Base
import sqlalchemy as sa

class AccountModel(Base):
    __tablename__ = 'accounts'
    __table_args__ = (
        sa.UniqueConstraint('account_number', name='uq_account_number'),
        sa.Index('ix_accounts_created', sa.desc('created_at'), sa.desc('id')),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    title: Mapped[str] = mapped_column(sa.String())
    account_number: Mapped[str] = mapped_column(sa.String(),
                                                nullable=False)
    opened_on: Mapped[date] = mapped_column(sa.Date())
    billing_profile: Mapped['BillingProfileModel | None'] = relationship(
        back_populates='account', uselist=False
    )

