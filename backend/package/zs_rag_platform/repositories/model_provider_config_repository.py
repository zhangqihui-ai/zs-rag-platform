from __future__ import annotations

from typing import Any

from sqlalchemy import func, select

from zs_rag_platform.storage.postgres.manager import pg_manager
from zs_rag_platform.storage.postgres.models_business import ModelProviderConfig
from zs_rag_platform.utils.crypto import encrypt_model_api_key


class ModelProviderConfigRepository:
    """模型提供商配置数据访问层"""

    async def list(self) -> list[ModelProviderConfig]:
        async with pg_manager.get_async_session_context() as session:
            result = await session.execute(select(ModelProviderConfig))
            return list(result.scalars().all())

    async def count(self) -> int:
        async with pg_manager.get_async_session_context() as session:
            result = await session.execute(select(func.count(ModelProviderConfig.provider_id)))
            return int(result.scalar() or 0)

    async def get_by_provider_id(self, provider_id: str) -> ModelProviderConfig | None:
        async with pg_manager.get_async_session_context() as session:
            result = await session.execute(
                select(ModelProviderConfig).where(ModelProviderConfig.provider_id == provider_id)
            )
            return result.scalar_one_or_none()

    async def upsert(self, provider_id: str, data: dict[str, Any]) -> ModelProviderConfig:
        payload = dict(data)
        raw_api_key = payload.pop("api_key", None)
        if raw_api_key is not None:
            payload["api_key_encrypted"] = encrypt_model_api_key((raw_api_key or "").strip()) or None

        async with pg_manager.get_async_session_context() as session:
            result = await session.execute(
                select(ModelProviderConfig).where(ModelProviderConfig.provider_id == provider_id)
            )
            existing = result.scalar_one_or_none()
            if existing is None:
                item = ModelProviderConfig(provider_id=provider_id, **payload)
                session.add(item)
            else:
                for key, value in payload.items():
                    if key not in {"provider_id", "created_by"}:
                        setattr(existing, key, value)
                item = existing
        return item

    async def set_system_default(self, provider_id: str) -> None:
        async with pg_manager.get_async_session_context() as session:
            result = await session.execute(select(ModelProviderConfig))
            for item in result.scalars().all():
                item.is_system_default = item.provider_id == provider_id

    async def delete(self, provider_id: str) -> bool:
        async with pg_manager.get_async_session_context() as session:
            result = await session.execute(
                select(ModelProviderConfig).where(ModelProviderConfig.provider_id == provider_id)
            )
            existing = result.scalar_one_or_none()
            if existing is None:
                return False
            await session.delete(existing)
        return True
