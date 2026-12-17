from uuid import UUID

from exceptions import AlreadyExistsError, NotFound
from mappers.accounts import to_orm, to_dto, to_page, profile_to_orm, apply_update
from models import AccountModel
from repos.accounts import AccountRepo
from schemas.accounts import AccountCreate, Account, AccountUpdate
from schemas.pagination import PaginationParams, Page
from config import settings
from gateways.base import InvoiceGateway


class AccountService:
    def __init__(self, repo: AccountRepo, gateway: InvoiceGateway) -> None:
        self.repo = repo
        self.gateway = gateway

    async def _get_or_raise(self, account_id: UUID) -> AccountModel:
        account = await self.repo.get(account_id)
        if account is None:
            raise NotFound(f'Account with id {account_id} was not found.')
        return account

    async def list_accounts(self, params: PaginationParams) -> Page[Account]:
        return to_page(await self.repo.get_with_pagination(params), params)

    async def create(self, payload: AccountCreate) -> Account:
        account = to_orm(payload)
        invoice = None
        if account.billing_profile is not None:
            invoice = await self.gateway.issue(
                account_id=account.id,
                amount=settings.invoice_amount,
                currency=account.billing_profile.currency,
            )
            account.invoice_id = invoice.id
        saved = await self.repo.create(account)
        if saved is None:
            raise AlreadyExistsError(f'Account with number {payload.account_number} already exists')
        return to_dto(await self._get_or_raise(saved.id), invoice)

    async def get(self, account_id: UUID) -> Account:
        account = await self._get_or_raise(account_id)
        invoice = None
        if account.invoice_id is not None:
            invoice = await self.gateway.get(account.invoice_id)
        return to_dto(account, invoice)

    async def update(self, account_id: UUID, payload: AccountUpdate)-> Account:
        await self.repo.lock(AccountModel, account_id)
        account = await self._get_or_raise(account_id)
        account = apply_update(account, payload)
        if payload.billing_profile is not None:
            if account.billing_profile is not None:
                account.billing_profile.is_deleted = True
            account.billing_profile = profile_to_orm(payload.billing_profile)
        await self.repo.save(account)
        return to_dto(await self._get_or_raise(account_id))

    async def delete(self, account_id: UUID) -> None:
        account = await self._get_or_raise(account_id)
        account.is_deleted = True
        if account.billing_profile is not None:
            account.billing_profile.is_deleted = True
        await self.repo.save(account)

