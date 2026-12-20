from typing import Annotated

import httpx
from fastapi import Depends, Request
from gateways.invoices import HttpInvoiceGateway
from gateways.retry import RetryBudget

def get_invoice_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.invoice_client

def get_retry_budget(request: Request) -> RetryBudget:
    return request.app.state.retry_budget

def get_invoice_gateway(
        client: Annotated[httpx.AsyncClient, Depends(get_invoice_client)],
        budget: Annotated[RetryBudget, Depends(get_retry_budget)]
) -> HttpInvoiceGateway:
    return HttpInvoiceGateway(client, budget)

