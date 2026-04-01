from __future__ import annotations

from pathlib import PurePosixPath
from typing import Any

from deepagents.backends import FilesystemBackend
from deepagents.backends.protocol import EditResult, FileDownloadResponse, FileInfo, FileUploadResponse, WriteResult

from zs_rag_platform.utils.logging_config import logger

from .paths import ensure_thread_dirs, get_virtual_path_prefix, sandbox_user_data_dir


def _normalize_path(path: str) -> str:
    raw = str(path or "").strip()
    if not raw:
        raise ValueError("path is required")
    normalized = "/" + raw.lstrip("/")
    pure = PurePosixPath(normalized)
    if ".." in pure.parts:
        raise ValueError("path traversal is not allowed")
    return str(pure)


def _describe_read_error(file_path: str, exc: Exception) -> str:
    if isinstance(exc, FileNotFoundError):
        return f"Error: File '{file_path}' not found"
    if isinstance(exc, IsADirectoryError):
        return f"Error: Path '{file_path}' is a directory"
    if isinstance(exc, PermissionError):
        return f"Error: Access denied for '{file_path}'"
    if isinstance(exc, ValueError):
        return f"Error: Invalid path '{file_path}': {exc}"
    detail = str(exc).strip()
    if detail:
        return f"Error: Failed to read '{file_path}': {detail}"
    return f"Error: Failed to read '{file_path}'"


def _looks_like_binary(content: bytes) -> bool:
    if not content:
        return False
    if b"\x00" in content:
        return True
    try:
        content.decode("utf-8")
        return False
    except UnicodeDecodeError:
        return True


class ProvisionerSandboxBackend(FilesystemBackend):
    """线程级本地文件后端。

    兼容旧的 sandbox 路径协议，但不再依赖外部 sandbox-provisioner 或 agent-sandbox。
    仅保留线程 user-data 目录下的本地文件读写能力。
    """

    def __init__(self, thread_id: str, *, visible_skills: list[str] | None = None):
        self._thread_id = str(thread_id or "").strip()
        if not self._thread_id:
            raise ValueError("thread_id is required for ProvisionerSandboxBackend")

        self._visible_skills = list(visible_skills or [])
        ensure_thread_dirs(self._thread_id)
        self._virtual_prefix = get_virtual_path_prefix().rstrip("/")
        self._root_dir = sandbox_user_data_dir(self._thread_id)
        super().__init__(root_dir=self._root_dir, virtual_mode=True)

    @property
    def id(self) -> str:
        return self._thread_id

    def _to_backend_path(self, path: str | None) -> str:
        normalized = _normalize_path(path or "/")
        if normalized == "/":
            return "/"
        if normalized == self._virtual_prefix:
            return "/"
        if normalized.startswith(f"{self._virtual_prefix}/"):
            stripped = normalized[len(self._virtual_prefix) :]
            return stripped if stripped.startswith("/") else f"/{stripped}"
        if normalized.startswith("/home/gem/"):
            raise PermissionError(f"path must start with {self._virtual_prefix}")
        return normalized

    def _to_virtual_path(self, path: str | None) -> str:
        normalized = _normalize_path(path or "/")
        if normalized == "/":
            return self._virtual_prefix or "/"
        return f"{self._virtual_prefix}{normalized}"

    def _remap_file_info(self, info: FileInfo) -> FileInfo:
        remapped = dict(info)
        remapped["path"] = self._to_virtual_path(str(info.get("path") or "/"))
        return remapped

    def ls_info(self, path: str) -> list[FileInfo]:
        infos = super().ls_info(self._to_backend_path(path))
        return [self._remap_file_info(info) for info in infos]

    def read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str:
        try:
            return super().read(self._to_backend_path(file_path), offset=offset, limit=limit)
        except Exception as exc:  # noqa: BLE001
            return _describe_read_error(file_path, exc)

    def write(self, file_path: str, content: str) -> WriteResult:
        result = super().write(self._to_backend_path(file_path), content)
        if getattr(result, "path", None):
            result.path = self._to_virtual_path(result.path)
        return result

    def edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> EditResult:
        result = super().edit(self._to_backend_path(file_path), old_string, new_string, replace_all=replace_all)
        if getattr(result, "path", None):
            result.path = self._to_virtual_path(result.path)
        return result

    def grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list[dict[str, Any]] | str:
        result = super().grep_raw(pattern=pattern, path=self._to_backend_path(path or "/"), glob=glob)
        if isinstance(result, str):
            return result
        remapped: list[dict[str, Any]] = []
        for item in result:
            entry = dict(item)
            if "path" in entry:
                entry["path"] = self._to_virtual_path(str(entry["path"] or "/"))
            remapped.append(entry)
        return remapped

    def glob_info(self, pattern: str, path: str = "/") -> list[FileInfo]:
        infos = super().glob_info(pattern=pattern, path=self._to_backend_path(path))
        return [self._remap_file_info(info) for info in infos]

    def upload_files(self, files: list[tuple[str, bytes]]) -> list[FileUploadResponse]:
        mapped_files = [(self._to_backend_path(path), content) for path, content in files]
        responses = super().upload_files(mapped_files)
        remapped: list[FileUploadResponse] = []
        for response in responses:
            remapped.append(
                FileUploadResponse(
                    path=self._to_virtual_path(response.path),
                    error=response.error,
                )
            )
        return remapped

    def download_files(self, paths: list[str]) -> list[FileDownloadResponse]:
        mapped_paths = [self._to_backend_path(path) for path in paths]
        responses = super().download_files(mapped_paths)
        remapped: list[FileDownloadResponse] = []
        for original_path, response in zip(paths, responses, strict=False):
            remapped.append(
                FileDownloadResponse(
                    path=self._to_virtual_path(response.path) if getattr(response, "path", None) else original_path,
                    content=response.content,
                    error=response.error,
                )
            )
        return remapped
