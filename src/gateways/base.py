from decimal import Decimal
from typing import Protocol
from uuid import UUID

from schemas.invoices import Invoice

class InvoiceGateway(Protocol):
    async def issue(self, account_id: UUID, amount: Decimal, currency: str) -> Invoice: ...
    async def get(self, invoice_id: UUID) -> Invoice | None: ...