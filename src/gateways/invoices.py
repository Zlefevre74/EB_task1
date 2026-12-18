import logging
from decimal import Decimal
from uuid import UUID

import httpx

from exceptions import ServiceUnavailable
from gateways.base import InvoiceGateway
from gateways.budget import RetryBudget
from gateways.retry import RETRYABLE_EXCEPTIONS, with_retry
from schemas.invoices import Invoice

logger = logging.getLogger(__name__)

class HttpInvoiceGateway:
    def __init__(self, client: httpx.AsyncClient, budget: RetryBudget) -> None:
        self.client = client
        self.budget = budget

    async def issue(self, account_id: UUID, amount: Decimal, currency: str) -> Invoice:
        try:
            response = await self.client.post(
                '/invoices/',
                json={
                    'account_id': str(account_id),
                    'amount': str(amount),
                    'currency': currency
                },
            )
        except RETRYABLE_EXCEPTIONS as error:
            raise ServiceUnavailable('Invoicing service is unavailable') from error
        response.raise_for_status()
        return Invoice.model_validate(response.json())

    async def get(self, invoice_id: UUID) -> Invoice | None:
        try:
            response = await with_retry(lambda: self.client.get(f'/invoices/{invoice_id}'), self.budget)
        except (*RETRYABLE_EXCEPTIONS, httpx.HTTPStatusError) as error:
            logger.warning(
                'Invoice %s could not be read: %s. Retry budget tokens: %.2f',
                invoice_id, error, self.budget.tokens,
            )
            return None
        if response.status_code == httpx.codes.NOT_FOUND:
            return None
        response.raise_for_status()
        return Invoice.model_validate(response.json())