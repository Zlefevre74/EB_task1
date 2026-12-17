from decimal import Decimal
from uuid import UUID

import httpx

from schemas.invoices import Invoice
from gateways.retry import with_retry
from gateways.retry import RetryBudget

class HttpInvoiceGateway:
    def __init__(self, client: httpx.AsyncClient, budget: RetryBudget) -> None:
        self.client = client
        self.budget = budget

    async def issue(self, account_id: UUID, amount: Decimal, currency: str) -> Invoice:
        response = await self.client.post(
            '/invoices/',
            json={
                'account_id': str(account_id),
                'amount': str(amount),
                'currency': currency
            },
        )
        response.raise_for_status()
        return Invoice.model_validate(response.json())

    async def get(self, invoice_id: UUID) -> Invoice | None:
        response = await with_retry(lambda: self.client.get(f'/invoices/{invoice_id}'), self.budget)
        if response.status_code == httpx.codes.NOT_FOUND:
            return None
        response.raise_for_status()
        return Invoice.model_validate(response.json())