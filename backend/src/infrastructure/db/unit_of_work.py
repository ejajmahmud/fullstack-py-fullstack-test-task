from __future__ import annotations

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import NullPool

from src.core.config import get_settings
from src.infrastructure.db.engine import get_session_factory
from src.infrastructure.db.repositories.alerts import SqlAlchemyAlertRepository
from src.infrastructure.db.repositories.files import SqlAlchemyFileRepository


class SqlAlchemyUnitOfWork:
    """Async Unit of Work backed by SQLAlchemy.

    Usage:
        async with SqlAlchemyUnitOfWork() as uow:
            ...
            await uow.commit()
    """

    files: SqlAlchemyFileRepository
    alerts: SqlAlchemyAlertRepository

    def __init__(
        self,
        session_factory: async_sessionmaker[AsyncSession] | None = None,
    ) -> None:
        self._session_factory = session_factory or get_session_factory()
        self._session: AsyncSession | None = None

    async def __aenter__(self) -> "SqlAlchemyUnitOfWork":
        self._session = self._session_factory()
        self.files = SqlAlchemyFileRepository(self._session)
        self.alerts = SqlAlchemyAlertRepository(self._session)
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        assert self._session is not None
        try:
            if exc_type is not None:
                await self._session.rollback()
        finally:
            await self._session.close()
            self._session = None

    async def commit(self) -> None:
        assert self._session is not None
        await self._session.commit()

    async def rollback(self) -> None:
        assert self._session is not None
        await self._session.rollback()


class IsolatedUnitOfWork(SqlAlchemyUnitOfWork):
    """Unit of Work with a private, NullPool engine.

    Designed for short-lived contexts that own their event loop (e.g. Celery
    tasks invoked via ``asyncio.run``). Each task creates and disposes of its
    own engine, avoiding stale connection pool entries bound to closed loops.
    """

    def __init__(self) -> None:
        self._engine: AsyncEngine = create_async_engine(
            get_settings().database_url, poolclass=NullPool
        )
        super().__init__(
            session_factory=async_sessionmaker(self._engine, expire_on_commit=False)
        )

    async def __aexit__(self, exc_type, exc, tb) -> None:
        try:
            await super().__aexit__(exc_type, exc, tb)
        finally:
            await self._engine.dispose()
