from typing import Annotated

import httpx
from fastapi import Depends, Request
from gateways.invoices import HttpInvoiceGateway

def get_invoice_client(request: Request) -> httpx.AsyncClient:
    return request.app.state.invoice_client

def get_invoice_gateway(client: Annotated[httpx.AsyncClient, Depends(get_invoice_client)]) -> HttpInvoiceGateway:
    return HttpInvoiceGateway(client)