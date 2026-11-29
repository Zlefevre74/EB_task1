from sqlalchemy.orm import mapped_column, Mapped, relationship
from uuid import UUID, uuid4
from .base import Base, _values
from enums.billing import PaymentMethod
import sqlalchemy as sa

class BillingProfileModel(Base):
    __tablename__ = 'billing_profiles'

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    account_id: Mapped[UUID] = mapped_column(
     sa.ForeignKey('accounts.id'), nullable=False, unique=True
    )
    payment_method: Mapped[PaymentMethod] = mapped_column(
        sa.Enum(PaymentMethod, name='payment_method',
        values_callable=_values)
    )
    currency: Mapped[str] = mapped_column(sa.String(3))
    account: Mapped['AccountModel'] = relationship(back_populates='billing_profile')
    billing_email: Mapped[str] = mapped_column(sa.String())