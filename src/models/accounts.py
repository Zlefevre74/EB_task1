from sqlalchemy.orm import mapped_column, Mapped, relationship
from datetime import date
from .base import Base
import sqlalchemy as sa
from uuid import UUID

class AccountModel(Base):
    __tablename__ = 'accounts'
    __table_args__ = (
        sa.UniqueConstraint('account_number', name='uq_account_number'),
    )

    title: Mapped[str] = mapped_column(sa.String())
    account_number: Mapped[str] = mapped_column(sa.String(),
                                                nullable=False)
    opened_on: Mapped[date] = mapped_column(sa.Date())
    invoice_id: Mapped[UUID | None] = mapped_column(sa.Uuid(), nullable=True)
    billing_profile: Mapped['BillingProfileModel | None'] = relationship(
        back_populates='account', uselist=False
    )

