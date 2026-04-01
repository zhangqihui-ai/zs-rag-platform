"""
应用配置模块

使用 Pydantic BaseModel 实现配置管理，支持：
- 从 TOML 文件加载用户配置
- 仅保存用户修改过的配置项
- 默认配置定义在代码中
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

import tomli
import tomli_w
from pydantic import BaseModel, Field, PrivateAttr

from zs_rag_platform.config.static.models import (
    DEFAULT_CHAT_MODEL_PROVIDERS,
    DEFAULT_EMBED_MODELS,
    DEFAULT_RERANKERS,
    ChatModelProvider,
    EmbedModelInfo,
    RerankerInfo,
)
from zs_rag_platform.utils.logging_config import logger


class Config(BaseModel):
    """应用配置类"""

    # ============================================================
    # 基础配置
    # ============================================================
    save_dir: str = Field(default="saves", description="保存目录")
    model_dir: str = Field(default="", description="本地模型目录")

    # ============================================================
    # 功能开关
    # ============================================================
    enable_reranker: bool = Field(default=False, description="是否开启重排序")
    enable_content_guard: bool = Field(default=False, description="是否启用内容审查")
    enable_content_guard_llm: bool = Field(default=False, description="是否启用LLM内容审查")
    enable_web_search: bool = Field(default=False, description="是否启用网络搜索")

    # ============================================================
    # 模型配置
    # ============================================================
    default_model: str = Field(
        default="siliconflow/Pro/MiniMaxAI/MiniMax-M2.5",
        description="默认对话模型",
    )
    fast_model: str = Field(
        default="siliconflow/Pro/MiniMaxAI/MiniMax-M2.5",
        description="快速响应模型",
    )
    embed_model: str = Field(
        default="siliconflow/Pro/BAAI/bge-m3",
        description="默认 Embedding 模型",
    )
    reranker: str = Field(
        default="siliconflow/Pro/BAAI/bge-reranker-v2-m3",
        description="默认 Re-Ranker 模型",
    )
    content_guard_llm_model: str = Field(
        default="siliconflow/Pro/MiniMaxAI/MiniMax-M2.5",
        description="内容审查LLM模型",
    )

    # ============================================================
    # 智能体配置
    # ============================================================
    default_agent_id: str = Field(default="ChatbotAgent", description="默认智能体ID")

    # ============================================================
    # 工作目录映射配置
    # ============================================================
    sandbox_virtual_path_prefix: str = Field(default="/home/gem/user-data", description="线程文件虚拟目录前缀")

    # ============================================================
    # 模型信息（只读，不持久化）
    # ============================================================
    model_names: dict[str, ChatModelProvider] = Field(
        default_factory=lambda: DEFAULT_CHAT_MODEL_PROVIDERS.copy(),
        description="聊天模型提供商配置",
        exclude=True,
    )
    embed_model_names: dict[str, EmbedModelInfo] = Field(
        default_factory=lambda: DEFAULT_EMBED_MODELS.copy(),
        description="嵌入模型配置",
        exclude=True,
    )
    reranker_names: dict[str, RerankerInfo] = Field(
        default_factory=lambda: DEFAULT_RERANKERS.copy(),
        description="重排序模型配置",
        exclude=True,
    )

    # ============================================================
    # 运行时状态（不持久化）
    # ============================================================
    model_provider_status: dict[str, bool] = Field(
        default_factory=dict,
        description="模型提供商可用状态",
        exclude=True,
    )
    valuable_model_provider: list[str] = Field(
        default_factory=list,
        description="可用的模型提供商列表",
        exclude=True,
    )

    # 内部状态
    _config_file: Path | None = PrivateAttr(default=None)
    _user_modified_fields: set[str] = PrivateAttr(default_factory=set)
    _modified_providers: set[str] = PrivateAttr(default_factory=set)  # 记录具体修改的模型提供商

    model_config = {"arbitrary_types_allowed": True, "extra": "allow"}

    def __init__(self, **data):
        super().__init__(**data)
        self._setup_paths()
        self._load_user_config()
        self._load_custom_providers()
        self._handle_environment()

    def _setup_paths(self) -> None:
        """设置配置文件路径"""
        self.save_dir = os.getenv("SAVE_DIR") or self.save_dir
        self._config_file = Path(self.save_dir) / "config" / "base.toml"
        self._config_file.parent.mkdir(parents=True, exist_ok=True)

    def _load_user_config(self) -> None:
        """从 TOML 文件加载用户配置"""
        if not self._config_file or not self._config_file.exists():
            logger.info(f"Config file not found, using defaults: {self._config_file}")
            return

        logger.info(f"Loading config from {self._config_file}")
        try:
            with open(self._config_file, "rb") as f:
                user_config = tomli.load(f)

            # 记录用户修改的字段
            self._user_modified_fields = set(user_config.keys())

            # 更新配置
            for key, value in user_config.items():
                if key == "model_names":
                    # 特殊处理模型配置
                    self._load_model_names(value)
                elif hasattr(self, key):
                    setattr(self, key, value)
                else:
                    logger.warning(f"Unknown config key: {key}")

            # 确保默认智能体为 ChatbotAgent（兼容旧配置）
            if not self.default_agent_id:
                self.default_agent_id = "ChatbotAgent"
                logger.info("default_agent_id not set, using default: ChatbotAgent")

        except Exception as e:
            logger.error(f"Failed to load config from {self._config_file}: {e}")

    def _load_model_names(self, model_names_data: dict[str, Any]) -> None:
        """加载用户自定义的模型配置"""
        for provider, provider_data in (model_names_data or {}).items():
            try:
                if provider in self.model_names:
                    # 合并现有提供商的配置
                    merged = self.model_names[provider].model_dump() | dict(provider_data or {})
                    self.model_names[provider] = ChatModelProvider(**merged)
                else:
                    # 添加新的提供商
                    self.model_names[provider] = ChatModelProvider(**provider_data)
            except Exception as e:  # noqa: BLE001
                logger.warning(f"Skip invalid model provider config {provider}: {e}")

    def _load_custom_providers(self) -> None:
        """从独立的TOML文件加载自定义供应商配置"""
        custom_config_file = self._config_file.parent / "custom_providers.toml"

        if not custom_config_file.exists():
            logger.info(f"Custom providers config file not found: {custom_config_file}")
            return

        logger.info(f"Loading custom providers from {custom_config_file}")
        try:
            with open(custom_config_file, "rb") as f:
                custom_config = tomli.load(f)

            # 加载自定义供应商
            if "model_names" in custom_config:
                self._load_custom_model_providers(custom_config["model_names"])

        except Exception as e:
            logger.error(f"Failed to load custom providers from {custom_config_file}: {e}")

    def _load_custom_model_providers(self, providers_data: dict[str, Any]) -> None:
        """加载自定义模型供应商"""
        for provider, provider_data in (providers_data or {}).items():
            try:
                payload = dict(provider_data or {})
                payload["custom"] = True
                self.model_names[provider] = ChatModelProvider(**payload)
            except Exception as e:  # noqa: BLE001
                logger.warning(f"Skip invalid custom provider {provider}: {e}")

    def _handle_environment(self) -> None:
        """处理环境变量和运行时状态"""
        # 处理模型目录
        self.model_dir = os.environ.get("MODEL_DIR") or self.model_dir
        if self.model_dir:
            if os.path.exists(self.model_dir):
                logger.debug(f"Model directory ({self.model_dir}) contains: {os.listdir(self.model_dir)}")
            else:
                logger.debug(f"Model directory ({self.model_dir}) does not exist. If not configured, please ignore it.")

        # 检查模型提供商的环境变量
        self.model_provider_status = {}
        for provider, info in self.model_names.items():
            env_var = info.env
            page_api_key = (getattr(info, "api_key", "") or "").strip()

            if env_var == "NO_API_KEY":
                self.model_provider_status[provider] = True
            else:
                env_api_key = (os.environ.get(env_var) or "").strip()
                self.model_provider_status[provider] = bool(page_api_key or env_api_key or info.custom)

        # 检查网络搜索
        if os.getenv("TAVILY_API_KEY"):
            self.enable_web_search = True

        # 获取可用的模型提供商
        self.valuable_model_provider = [k for k, v in self.model_provider_status.items() if v]

        # 处理线程文件虚拟路径配置
        self.sandbox_virtual_path_prefix = (
            os.getenv("SANDBOX_VIRTUAL_PATH_PREFIX") or self.sandbox_virtual_path_prefix or "/home/gem/user-data"
        ).strip()
        if not self.sandbox_virtual_path_prefix.startswith("/"):
            self.sandbox_virtual_path_prefix = f"/{self.sandbox_virtual_path_prefix}"

        if not self.valuable_model_provider:
            logger.warning("No model provider available. You can configure API keys in Settings > 模型配置.")

    def save(self) -> None:
        """保存配置到 TOML 文件（仅保存非模型 provider 的用户配置）"""
        if not self._config_file:
            logger.warning("Config file path not set")
            return

        logger.info(f"Saving config to {self._config_file}")

        default_config = Config.model_construct()

        user_modified = {}
        for field_name in self.model_fields.keys():
            field_info = self.model_fields[field_name]
            if field_info.exclude:
                continue

            current_value = getattr(self, field_name)
            default_value = getattr(default_config, field_name)
            if current_value != default_value:
                user_modified[field_name] = current_value

        try:
            with open(self._config_file, "wb") as f:
                tomli_w.dump(user_modified, f)
            logger.info(f"Config saved to {self._config_file}")
        except Exception as e:
            logger.error(f"Failed to save config to {self._config_file}: {e}")

    def dump_config(self) -> dict[str, Any]:
        """导出配置为字典（用于 API 返回）"""
        config_dict = self.model_dump(
            exclude={
                "model_names",
                "embed_model_names",
                "reranker_names",
                "model_provider_status",
                "valuable_model_provider",
            }
        )

        # 添加模型信息（转换为字典格式供前端使用，不返回明文 API Key）
        from zs_rag_platform.utils.crypto import mask_secret

        config_dict["model_names"] = {}
        for provider, info in self.model_names.items():
            provider_info = info.model_dump()
            provider_info["api_key_masked"] = mask_secret(provider_info.get("api_key", ""))
            provider_info["api_key_configured"] = bool((provider_info.get("api_key", "") or "").strip())
            provider_info["api_key"] = ""
            config_dict["model_names"][provider] = provider_info
        config_dict["embed_model_names"] = {
            model_id: info.model_dump() for model_id, info in self.embed_model_names.items()
        }
        config_dict["reranker_names"] = {model_id: info.model_dump() for model_id, info in self.reranker_names.items()}

        # 添加运行时状态信息
        config_dict["model_provider_status"] = self.model_provider_status
        config_dict["valuable_model_provider"] = self.valuable_model_provider

        fields_info = {}
        for field_name, field_info in Config.model_fields.items():
            if not field_info.exclude:  # 排除内部字段
                fields_info[field_name] = {
                    "des": field_info.description,
                    "default": field_info.default,
                    "type": field_info.annotation.__name__
                    if hasattr(field_info.annotation, "__name__")
                    else str(field_info.annotation),
                    "exclude": field_info.exclude if hasattr(field_info, "exclude") else False,
                }
        config_dict["_config_items"] = fields_info

        return config_dict

    def get_model_choices(self) -> list[str]:
        """获取所有可用的聊天模型列表"""
        choices = []
        for provider, info in self.model_names.items():
            if self.model_provider_status.get(provider, False):
                for model in info.models:
                    choices.append(f"{provider}/{model}")
        return choices

    def _normalize_provider_data(self, provider_id: str, provider_data: dict[str, Any], *, custom: bool) -> ChatModelProvider:
        payload = dict(provider_data or {})
        if "env" in payload and payload["env"]:
            env_value = payload["env"]
            if isinstance(env_value, str) and env_value.startswith("${") and env_value.endswith("}"):
                payload["env"] = env_value[2:-1]
        payload["custom"] = custom

        if provider_id in self.model_names:
            payload = self.model_names[provider_id].model_dump() | payload
            payload["custom"] = custom

        if custom:
            env_value = (payload.get("env") or "").strip()
            api_key_value = (payload.get("api_key") or "").strip()
            if env_value.lower() in {"", "none", "null", "无"}:
                payload["env"] = "NO_API_KEY"
            elif not api_key_value and env_value != "NO_API_KEY" and not re.fullmatch(r"[A-Z][A-Z0-9_]*", env_value):
                payload["api_key"] = env_value
                payload["env"] = "NO_API_KEY"

        return ChatModelProvider(**payload)

    def _provider_to_record(self, provider_id: str, provider: ChatModelProvider, *, updated_by: str | None) -> dict[str, Any]:
        env_value = (provider.env or "").strip()
        api_key_value = (provider.api_key or "").strip()
        if provider.custom and env_value.lower() in {"", "none", "null", "无"}:
            env_value = "NO_API_KEY"
        elif provider.custom and not api_key_value and env_value != "NO_API_KEY" and not re.fullmatch(r"[A-Z][A-Z0-9_]*", env_value):
            api_key_value = env_value
            env_value = "NO_API_KEY"

        return {
            "name": provider.name,
            "url": provider.url,
            "base_url": provider.base_url,
            "default_model": provider.default,
            "env": env_value,
            "api_key": api_key_value,
            "models": provider.models,
            "custom": bool(provider.custom),
            "updated_by": updated_by,
            "created_by": updated_by,
            "is_system_default": self.default_model.startswith(f"{provider_id}/"),
        }

    def _clear_legacy_model_provider_files(self) -> None:
        if not self._config_file:
            return

        try:
            if self._config_file.exists():
                with open(self._config_file, "rb") as f:
                    user_config = tomli.load(f)
                if "model_names" in user_config:
                    user_config.pop("model_names", None)
                    with open(self._config_file, "wb") as f:
                        tomli_w.dump(user_config, f)
                    logger.info(f"Removed legacy model_names from {self._config_file}")
        except Exception as e:
            logger.warning(f"Failed to clean legacy provider config file {self._config_file}: {e}")

        custom_config_file = self._config_file.parent / "custom_providers.toml"
        try:
            if custom_config_file.exists():
                with open(custom_config_file, "wb") as f:
                    tomli_w.dump({}, f)
                logger.info(f"Cleared legacy custom providers file {custom_config_file}")
        except Exception as e:
            logger.warning(f"Failed to clear legacy custom providers file {custom_config_file}: {e}")

    def _refresh_runtime_dependents(self) -> None:
        try:
            from zs_rag_platform.plugins.guard import content_guard

            content_guard.refresh_from_config()
        except Exception as e:
            logger.warning(f"Failed to refresh runtime dependents after model config update: {e}")

    async def initialize_model_providers_from_db(self) -> None:
        from zs_rag_platform.repositories.model_provider_config_repository import ModelProviderConfigRepository

        repo = ModelProviderConfigRepository()
        records = await repo.list()
        existing_map = {record.provider_id: record for record in records}
        existing_ids = set(existing_map.keys())
        has_system_default = any(record.is_system_default for record in records)

        if not existing_ids:
            logger.info("No model provider configs in database, migrating legacy file configuration")
        else:
            missing_ids = [provider_id for provider_id in self.model_names if provider_id not in existing_ids]
            if missing_ids:
                logger.info(f"Backfilling missing model provider configs into database: {missing_ids}")

        for provider_id, provider in self.model_names.items():
            existing = existing_map.get(provider_id)
            needs_insert = existing is None
            needs_key_repair = bool((provider.api_key or "").strip()) and (
                existing is not None and not (getattr(existing, "api_key_encrypted", None) or "").strip()
            )
            if needs_insert or needs_key_repair:
                await repo.upsert(provider_id, self._provider_to_record(provider_id, provider, updated_by="system"))

        if not has_system_default:
            await self.persist_system_default_model(updated_by="system")

        await self.load_model_providers_from_db()
        self._clear_legacy_model_provider_files()
        self._refresh_runtime_dependents()

    async def load_model_providers_from_db(self) -> None:
        from zs_rag_platform.config.static.models import DEFAULT_CHAT_MODEL_PROVIDERS
        from zs_rag_platform.repositories.model_provider_config_repository import ModelProviderConfigRepository
        from zs_rag_platform.utils.crypto import decrypt_model_api_key

        repo = ModelProviderConfigRepository()
        records = await repo.list()
        merged_model_names = {provider: info.model_copy(deep=True) for provider, info in DEFAULT_CHAT_MODEL_PROVIDERS.items()}

        system_default_model = ""
        for record in records:
            provider_payload = {
                "name": record.name,
                "url": record.url,
                "base_url": record.base_url,
                "default": record.default_model,
                "env": record.env,
                "api_key": decrypt_model_api_key(record.api_key_encrypted),
                "models": list(record.models or []),
                "custom": bool(record.custom),
            }
            merged_model_names[record.provider_id] = ChatModelProvider(**provider_payload)
            if record.is_system_default and record.default_model:
                system_default_model = f"{record.provider_id}/{record.default_model}"

        self.model_names = merged_model_names
        if system_default_model:
            self.default_model = system_default_model
        self._handle_environment()

    async def persist_system_default_model(self, updated_by: str | None = None) -> None:
        from zs_rag_platform.repositories.model_provider_config_repository import ModelProviderConfigRepository

        provider_id, _, _model_name = self.default_model.partition("/")
        if not provider_id:
            return
        repo = ModelProviderConfigRepository()
        await repo.set_system_default(provider_id)

    async def apply_config_updates_async(self, items: dict[str, Any], *, updated_by: str | None = None) -> None:
        self.update(items)
        self.save()
        if "default_model" in items:
            await self.persist_system_default_model(updated_by=updated_by)
        self._handle_environment()
        self._refresh_runtime_dependents()

    async def update_provider_settings_async(
        self,
        provider_id: str,
        *,
        models: list[str] | None = None,
        default_model: str | None = None,
        api_key: str | None = None,
        set_as_system_default: bool = False,
        updated_by: str | None = None,
    ) -> None:
        from zs_rag_platform.repositories.model_provider_config_repository import ModelProviderConfigRepository

        if provider_id not in self.model_names:
            raise ValueError(f"Unknown model provider: {provider_id}")

        provider = self.model_names[provider_id]
        if models is not None:
            cleaned = [m.strip() for m in models if isinstance(m, str) and m.strip()]
            if not cleaned:
                raise ValueError("models 不能为空")
            provider.models = cleaned

        if default_model is not None:
            cleaned_default = default_model.strip()
            if not cleaned_default:
                raise ValueError("default_model 不能为空")
            if cleaned_default not in provider.models:
                raise ValueError("default_model 必须在 models 列表中")
            provider.default = cleaned_default

        if api_key is not None and api_key.strip():
            provider.api_key = api_key.strip()

        self.model_names[provider_id] = provider
        repo = ModelProviderConfigRepository()
        await repo.upsert(provider_id, self._provider_to_record(provider_id, provider, updated_by=updated_by))

        if set_as_system_default:
            self.default_model = f"{provider_id}/{provider.default}"
            self.save()
            await self.persist_system_default_model(updated_by=updated_by)

        self._handle_environment()
        self._clear_legacy_model_provider_files()
        self._refresh_runtime_dependents()

    async def add_custom_provider_async(
        self, provider_id: str, provider_data: dict[str, Any], *, updated_by: str | None = None
    ) -> bool:
        from zs_rag_platform.repositories.model_provider_config_repository import ModelProviderConfigRepository

        if provider_id in self.model_names:
            logger.error(f"Provider ID already exists: {provider_id}")
            return False

        provider = self._normalize_provider_data(provider_id, provider_data, custom=True)
        self.model_names[provider_id] = provider
        repo = ModelProviderConfigRepository()
        await repo.upsert(provider_id, self._provider_to_record(provider_id, provider, updated_by=updated_by))
        self._handle_environment()
        self._clear_legacy_model_provider_files()
        self._refresh_runtime_dependents()
        logger.info(f"Added custom provider in database: {provider_id}")
        return True

    async def update_custom_provider_async(
        self, provider_id: str, provider_data: dict[str, Any], *, updated_by: str | None = None
    ) -> bool:
        from zs_rag_platform.repositories.model_provider_config_repository import ModelProviderConfigRepository

        if provider_id not in self.model_names:
            logger.error(f"Provider not found: {provider_id}")
            return False
        if not self.model_names[provider_id].custom:
            logger.error(f"Cannot update non-custom provider: {provider_id}")
            return False

        provider = self._normalize_provider_data(provider_id, provider_data, custom=True)
        self.model_names[provider_id] = provider
        repo = ModelProviderConfigRepository()
        await repo.upsert(provider_id, self._provider_to_record(provider_id, provider, updated_by=updated_by))
        self._handle_environment()
        self._clear_legacy_model_provider_files()
        self._refresh_runtime_dependents()
        logger.info(f"Updated custom provider in database: {provider_id}")
        return True

    async def delete_custom_provider_async(self, provider_id: str) -> bool:
        from zs_rag_platform.repositories.model_provider_config_repository import ModelProviderConfigRepository

        if provider_id not in self.model_names:
            logger.error(f"Provider not found: {provider_id}")
            return False
        if not self.model_names[provider_id].custom:
            logger.error(f"Cannot delete non-custom provider: {provider_id}")
            return False

        repo = ModelProviderConfigRepository()
        deleted = await repo.delete(provider_id)
        if not deleted:
            return False
        del self.model_names[provider_id]
        self._handle_environment()
        self._clear_legacy_model_provider_files()
        self._refresh_runtime_dependents()
        logger.info(f"Deleted custom provider from database: {provider_id}")
        return True

    def get_embed_model_choices(self) -> list[str]:
        """获取所有可用的嵌入模型列表"""
        return list(self.embed_model_names.keys())

    def get_reranker_choices(self) -> list[str]:
        """获取所有可用的重排序模型列表"""
        return list(self.reranker_names.keys())

    def update_provider_settings(
        self,
        provider_id: str,
        *,
        models: list[str] | None = None,
        default_model: str | None = None,
        api_key: str | None = None,
        set_as_system_default: bool = False,
    ) -> None:
        if provider_id not in self.model_names:
            raise ValueError(f"Unknown model provider: {provider_id}")

        provider = self.model_names[provider_id]

        if models is not None:
            cleaned = [m.strip() for m in models if isinstance(m, str) and m.strip()]
            if not cleaned:
                raise ValueError("models 不能为空")
            provider.models = cleaned

        if default_model is not None:
            cleaned_default = default_model.strip()
            if not cleaned_default:
                raise ValueError("default_model 不能为空")
            if cleaned_default not in provider.models:
                raise ValueError("default_model 必须在 models 列表中")
            provider.default = cleaned_default

        if api_key is not None:
            provider.api_key = api_key.strip()

        if set_as_system_default:
            if not provider.default:
                raise ValueError("供应商默认模型为空，无法设置为系统默认模型")
            self.default_model = f"{provider_id}/{provider.default}"

        self.model_names[provider_id] = provider
        self._save_models_to_file(provider_id)
        self.save()
        self._handle_environment()

    # ============================================================
    # 兼容旧代码的方法
    # ============================================================

    def __getitem__(self, key: str) -> Any:
        """支持字典式访问 config[key]"""
        logger.warning("Using deprecated dict-style access for Config. Please use attribute access instead.")
        return getattr(self, key, None)

    def __setitem__(self, key: str, value: Any):
        """支持字典式赋值 config[key] = value"""
        logger.warning("Using deprecated dict-style assignment for Config. Please use attribute access instead.")
        setattr(self, key, value)

    def update(self, other: dict[str, Any]) -> None:
        """批量更新配置（兼容旧代码）"""
        for key, value in other.items():
            if hasattr(self, key):
                setattr(self, key, value)
            else:
                logger.warning(f"Unknown config key: {key}")

    def _save_models_to_file(self, provider_name: str | None = None) -> None:
        """保存模型配置到主配置文件

        Args:
            provider_name: 如果提供，只保存特定provider的修改；否则保存所有model_names
        """
        if not self._config_file:
            logger.warning("Config file path not set")
            return

        logger.info(f"Saving models config to {self._config_file}")

        try:
            # 读取现有配置
            user_config = {}
            if self._config_file.exists():
                with open(self._config_file, "rb") as f:
                    user_config = tomli.load(f)

            # 初始化 model_names 配置（如果不存在）
            if "model_names" not in user_config:
                user_config["model_names"] = {}

            if provider_name:
                # 只保存特定 provider 的修改
                if provider_name in self.model_names:
                    user_config["model_names"][provider_name] = self.model_names[provider_name].model_dump()
                    # 记录具体修改的 provider
                    self._modified_providers.add(provider_name)
                    logger.info(f"Saved models config for provider: {provider_name}")
            else:
                # 保存所有 model_names
                user_config["model_names"] = {
                    provider: info.model_dump() for provider, info in self.model_names.items()
                }
                # 记录整个 model_names 字段的修改
                self._user_modified_fields.add("model_names")
                logger.info("Saved all models config")

            # 写入配置文件
            with open(self._config_file, "wb") as f:
                tomli_w.dump(user_config, f)
            logger.info(f"Models config saved to {self._config_file}")
        except Exception as e:
            logger.error(f"Failed to save models config to {self._config_file}: {e}")

    # ============================================================
    # 自定义供应商管理方法
    # ============================================================

    def add_custom_provider(self, provider_id: str, provider_data: dict[str, Any]) -> bool:
        """添加自定义供应商

        Args:
            provider_id: 供应商唯一标识符
            provider_data: 供应商配置数据

        Returns:
            是否添加成功
        """
        try:
            # 处理环境变量，移除 ${} 包裹
            if "env" in provider_data and provider_data["env"]:
                env_value = provider_data["env"]
                if isinstance(env_value, str) and env_value.startswith("${") and env_value.endswith("}"):
                    provider_data["env"] = env_value[2:-1]

            # 确保标记为自定义供应商
            provider_data["custom"] = True

            # 检查供应商ID是否已存在（无论是内置还是自定义）
            if provider_id in self.model_names:
                logger.error(f"Provider ID already exists: {provider_id}")
                return False

            # 添加到配置中
            self.model_names[provider_id] = ChatModelProvider(**provider_data)

            # 保存到自定义供应商配置文件
            self._save_custom_providers()

            # 重新处理环境变量
            self._handle_environment()

            logger.info(f"Added custom provider: {provider_id}")
            return True

        except Exception as e:
            logger.error(f"Failed to add custom provider {provider_id}: {e}")
            return False

    def update_custom_provider(self, provider_id: str, provider_data: dict) -> bool:
        """更新自定义供应商

        Args:
            provider_id: 供应商唯一标识符
            provider_data: 新的供应商配置数据

        Returns:
            是否更新成功
        """
        try:
            # 处理环境变量，移除 ${} 包裹
            if "env" in provider_data and provider_data["env"]:
                env_value = provider_data["env"]
                if isinstance(env_value, str) and env_value.startswith("${") and env_value.endswith("}"):
                    provider_data["env"] = env_value[2:-1]

            # 检查供应商是否存在且为自定义供应商
            if provider_id not in self.model_names:
                logger.error(f"Provider not found: {provider_id}")
                return False

            if not self.model_names[provider_id].custom:
                logger.error(f"Cannot update non-custom provider: {provider_id}")
                return False

            # 确保保持自定义供应商标记
            provider_data["custom"] = True

            # 更新供应商配置
            self.model_names[provider_id] = ChatModelProvider(**provider_data)

            # 保存到自定义供应商配置文件
            self._save_custom_providers()

            # 重新处理环境变量
            self._handle_environment()

            logger.info(f"Updated custom provider: {provider_id}")
            return True

        except Exception as e:
            logger.error(f"Failed to update custom provider {provider_id}: {e}")
            return False

    def delete_custom_provider(self, provider_id: str) -> bool:
        """删除自定义供应商

        Args:
            provider_id: 供应商唯一标识符

        Returns:
            是否删除成功
        """
        try:
            # 检查供应商是否存在且为自定义供应商
            if provider_id not in self.model_names:
                logger.error(f"Provider not found: {provider_id}")
                return False

            if not self.model_names[provider_id].custom:
                logger.error(f"Cannot delete non-custom provider: {provider_id}")
                return False

            # 从配置中删除
            del self.model_names[provider_id]

            # 保存到自定义供应商配置文件
            self._save_custom_providers()

            # 重新处理环境变量
            self._handle_environment()

            logger.info(f"Deleted custom provider: {provider_id}")
            return True

        except Exception as e:
            logger.error(f"Failed to delete custom provider {provider_id}: {e}")
            return False

    def get_custom_providers(self) -> dict[str, ChatModelProvider]:
        """获取所有自定义供应商

        Returns:
            自定义供应商字典
        """
        return {k: v for k, v in self.model_names.items() if v.custom}

    def _save_custom_providers(self) -> None:
        """保存自定义供应商到独立配置文件"""
        if not self._config_file:
            logger.warning("Config file path not set")
            return

        custom_config_file = self._config_file.parent / "custom_providers.toml"

        try:
            # 获取所有自定义供应商
            custom_providers = self.get_custom_providers()

            # 创建配置数据
            custom_config = {}
            if custom_providers:
                custom_config["model_names"] = {
                    provider: info.model_dump() for provider, info in custom_providers.items()
                }

            # 确保目录存在
            custom_config_file.parent.mkdir(parents=True, exist_ok=True)

            # 写入配置文件
            with open(custom_config_file, "wb") as f:
                tomli_w.dump(custom_config, f)

            logger.info(f"Custom providers saved to {custom_config_file}")

        except Exception as e:
            logger.error(f"Failed to save custom providers to {custom_config_file}: {e}")


# 全局配置实例
config = Config()
