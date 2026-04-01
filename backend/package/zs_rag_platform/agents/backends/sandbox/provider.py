from __future__ import annotations

import hashlib
from dataclasses import dataclass


def sandbox_id_for_thread(thread_id: str) -> str:
    digest = hashlib.sha256(thread_id.encode("utf-8")).hexdigest()
    return digest[:12]


@dataclass(slots=True)
class SandboxConnection:
    thread_id: str
    sandbox_id: str
    sandbox_url: str = "local://thread-user-data"


class ProvisionerSandboxProvider:
    """兼容旧接口的本地占位 provider。"""

    def get(self, thread_id: str, *, create_if_missing: bool = False) -> SandboxConnection | None:
        if not thread_id and not create_if_missing:
            return None
        return SandboxConnection(thread_id=thread_id, sandbox_id=sandbox_id_for_thread(thread_id))

    def acquire(self, thread_id: str) -> str:
        return sandbox_id_for_thread(thread_id)

    def shutdown(self) -> None:
        return None


_sandbox_provider = ProvisionerSandboxProvider()


def init_sandbox_provider() -> ProvisionerSandboxProvider:
    return _sandbox_provider


def get_sandbox_provider() -> ProvisionerSandboxProvider:
    return _sandbox_provider


def shutdown_sandbox_provider() -> None:
    return None
