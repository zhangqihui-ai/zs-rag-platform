# ZS RAG Platform

企业级 RAG 与知识图谱智能体平台，基于 LangGraph + Vue.js + FastAPI + LightRAG 架构构建。

## ✨ 功能特性

- **多智能体协作**: 基于 LangGraph 构建，支持复杂、可定制的任务流编排。
- **混合检索**: 集成多种 RAG 策略，包括向量检索、全文检索和知识图谱检索，提升信息召回的精准度。
- **知识图谱**: 内置知识图谱构建与查询能力，支持从非结构化文本中自动抽取实体和关系。
- **前端可视化**: 提供直观的用户界面，用于知识库管理、智能体对话、任务监控和图谱可视化。
- **高可扩展性**: 采用微服务思想和前后端分离架构，易于扩展和维护。

## ? 架构选型

项目采用现代化的前后端分离架构，通过 Docker Compose 进行容器化管理，确保了开发、测试和生产环境的一致性。

- **后端**: 
  - **Web 框架**: **FastAPI**，提供高性能的异步 API。
  - **智能体编排**: **LangGraph**，用于构建和运行可循环、有状态的多智能体应用。
  - **RAG 框架**: **LightRAG**，一个轻量级、模块化的 RAG 框架，简化了高级 RAG 流程的实现。
  - **数据库**: **PostgreSQL** (业务数据), **Neo4j** (图数据), **Milvus** (向量数据)。
  - **对象存储**: **MinIO**，用于存储知识库文件。
  - **缓存/消息队列**: **Redis**。

- **前端**:
  - **核心框架**: **Vue 3** (使用 Composition API)。
  - **构建工具**: **Vite**，提供极速的开发体验。
  - **状态管理**: **Pinia**。
  - **UI 组件库**: **Ant Design Vue**。
  - **数据可视化**: **ECharts** (图表), **AntV G6 / Sigma.js** (图谱)。

## ? 快速开始

1.  **环境准备**:
    - Docker & Docker Compose
    - Git
    - pnpm (用于前端包管理)
    - uv (用于后端 Python 包管理)

2.  **克隆项目**:
    ```bash
    git clone <your-repository-url>
    cd zs-rag-platform
    ```

3.  **配置环境**:
    复制环境变量模板文件，并根据需要修改其中的配置。
    ```bash
    cp .env.template .env
    ```

4.  **启动服务**:
    使用 `Makefile` 或 `docker-compose` 命令一键启动所有服务。
    ```bash
    # 推荐方式
    make up

    # 或者直接使用 docker-compose
    docker compose up -d
    ```

5.  **访问应用**:
    - 前端应用: `http://localhost:5173`
    - 后端 API 文档: `http://localhost:8000/docs`

## ? 开发

本项目支持热重载，在本地修改前端或后端代码后，容器内的服务会自动更新，无需重启。

- **查看日志**:
  ```bash
  # 查看后端日志
  docker logs api-dev --tail 100 -f

  # 查看前端日志
  docker logs web-dev --tail 100 -f
  ```

- **代码格式化**:
  ```bash
  make format
  ```
