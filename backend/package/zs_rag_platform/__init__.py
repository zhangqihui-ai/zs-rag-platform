from dotenv import load_dotenv

load_dotenv(".env", override=True)

import os  # noqa: E402
from concurrent.futures import ThreadPoolExecutor  # noqa: E402

from zs_rag_platform.config import config as config  # noqa: E402

__version__ = "0.6.0.beta2"

if os.getenv("ZS_RAG_PLATFORM_SKIP_APP_INIT") != "1":
    from zs_rag_platform.knowledge import graph_base as graph_base  # noqa: E402
    from zs_rag_platform.knowledge import knowledge_base as knowledge_base  # noqa: E402

executor = ThreadPoolExecutor()  # noqa: E402


def get_version():
    """Return the zs-rag-platform version."""
    return __version__
