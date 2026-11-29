from uuid import UUID, uuid4
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.orm import selectinload
from sqlalchemy import select
from models import AccountModel
from repos.base import BaseRepo
from exceptions.conflict import Conflict
from schemas.pagination import PaginationParams


class AccountRepo(BaseRepo):
    async def get(self, account_id: UUID) -> AccountModel | None:
        stmt = (
            select(AccountModel)
            .where(AccountModel.id == account_id,
                   AccountModel.is_deleted.is_(False))
            .options(selectinload(AccountModel.billing_profile))
        )
        res = await self.session.execute(stmt)
        return res.scalar_one_or_none()

    async def create(self, account: AccountModel) -> AccountModel:
        profile = account.billing_profile
        account.billing_profile = None
        stmt = (
            pg_insert(AccountModel)
            .values(
                id=uuid4(),
                title=account.title,
                account_number=account.account_number,
                opened_on=account.opened_on,
            )
            .on_conflict_do_nothing(index_elements=['account_number'])
            .returning(AccountModel.id)
        )
        new_id = (await self.session.execute(stmt)).scalar_one_or_none()
        if new_id is None:
            raise Conflict(f'Account with number {account.account_number} already exists')
        saved = await self.session.get(AccountModel, new_id)
        saved.billing_profile = profile
        await self.session.flush()
        return saved

    async def get_with_pagination(self, params: PaginationParams) -> list[AccountModel]:
        stmt = (
            select(AccountModel)
            .where(AccountModel.is_deleted.is_(False))
            .options(selectinload(AccountModel.billing_profile))
        )
        return await self.paginate(stmt, params)