from typing import Annotated, AsyncGenerator, Callable

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db import get_session, get_read_session
from repos.accounts import AccountRepo
from services.accounts import AccountService
from dependencies.invoices import get_invoice_gateway
from gateways.invoices import HttpInvoiceGateway


def account_service_dependency(
        session_dependency: Callable[[], AsyncGenerator[AsyncSession, None]],
) -> Callable[[AsyncSession, HttpInvoiceGateway], AccountService]:
    def dependency(
            session: Annotated[AsyncSession, Depends(session_dependency)],
            gateway: Annotated[HttpInvoiceGateway, Depends(get_invoice_gateway)]
    ) -> AccountService:
        return AccountService(AccountRepo(session), gateway)
    return dependency

get_read_account_service = account_service_dependency(get_read_session)
get_account_service = account_service_dependency(get_session)