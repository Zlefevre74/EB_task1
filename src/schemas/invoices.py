from datetime import date
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel

class Invoice(BaseModel):
    id: UUID
    account_id: UUID
    number: str
    amount: Decimal
    currency: str
    status: str
    issued_on: date
    due_on: date