# ZS RAG Platform - 开发指南 (Agent Guide)

## 1. 项目概览
本工程是一个企业级 RAG (Retrieval-Augmented Generation) 与知识图谱智能体平台，采用前后端分离架构。

- **核心架构**: LangGraph + Vue.js + FastAPI + LightRAG
- **主要能力**: 多智能体协作、知识库管理、知识图谱构建、工具调用、任务流编排。

## 2. 开发与调试 (Development & Debugging)
本项目完全通过 **Docker Compose** 进行管理，所有开发和调试都应在运行的容器环境中进行。

- **启动环境**: 使用 `docker compose up -d` 命令进行构建和启动。
- **热重载 (Hot-Reloading)**: 前端和后端均已配置热重载。在本地修改代码后，容器内的服务会自动检测并更新，**无需重启容器**。
- **状态检查**: 
  - 检查容器是否在后台运行: `docker ps`
  - 查看后端日志: `docker logs api-dev --tail 100 -f`
  - 查看前端日志: `docker logs web-dev --tail 100 -f`
- **注意事项**: 确保在修改 `.env` 环境变量后，需执行 `docker compose up -d` 以使配置生效。

## 3. 目录结构
```text
/
├── backend/                # 后端工程
│   ├── package/            # 核心业务逻辑包 (zs_rag_platform)
│   │   ├── agents/         # LangGraph 智能体定义
│   │   ├── knowledge/      # RAG 与知识图谱逻辑
│   │   ├── models/         # 数据库模型与 Pydantic 模式
│   │   ├── repositories/   # 数据持久化层
│   │   ├── services/       # 业务逻辑服务
│   │   ├── storage/        # 存储实现 (SQL, Vector, Graph, MinIO)
│   │   └── utils/          # 工具函数
│   ├── server/             # FastAPI 服务入口与路由
│   │   ├── routers/        # API 路由
│   │   └── utils/          # Web 框架相关的工具 (中间件、生命周期)
│   ├── scripts/            # 后端运维/初始化脚本
│   ├── test/               # 测试代码
│   ├── pyproject.toml      # 项目配置与依赖管理 (uv)
│   └── uv.lock             # 依赖锁定文件
├── web/                    # 前端工程 (Vue 3 + Vite)
│   ├── src/
│   │   ├── apis/           # API 请求封装
│   │   ├── components/     # 复用组件
│   │   ├── composables/    # 组合式函数 (Hooks)
│   │   ├── layouts/        # 页面布局
│   │   ├── router/         # 路由配置
│   │   ├── stores/         # Pinia 状态管理
│   │   ├── views/          # 业务页面
│   │   └── utils/          # 前端工具类
│   ├── package.json        # 依赖与脚本
│   └── vite.config.js      # Vite 配置
├── docker/                 # Docker 镜像构建相关文件
├── docs/                   # 项目文档
├── models/                 # 本地模型缓存或配置文件
├── scripts/                # 根目录全局脚本
├── Makefile                # 快捷指令集
├── docker-compose.yml      # 开发环境编排
└── .env.template           # 环境变量模板
```

## 4. 技术栈
- **后端**: Python 3.12+, FastAPI, LangChain, LangGraph, LightRAG, SQLAlchemy, Pydantic, Redis, Neo4j, Milvus, MinIO.
- **前端**: Vue 3, Vite, Pinia, Vue Router, Ant Design Vue, ECharts, AntV G6, Sigma.js.
- **工具**: uv (Python 包管理), pnpm (Node.js 包管理), Ruff (后端 Lint/Format), ESLint/Prettier (前端 Lint/Format), Docker & Docker Compose.

## 5. 通用开发规范
- **Git 提交规范**: 遵循 Angular 规范，例如 `feat: add knowledge graph view`, `fix: resolve auth token expiration`.
- **环境变量**: 严禁将敏感信息 (API Keys, Passwords) 直接硬编码在代码中。必须使用 `.env` 文件，并通过 `python-dotenv` 或 `process.env` 读取。
- **命名规范**:
  - 变量与函数: 小写字母加下划线 (`snake_case`) - 后端; 小驼峰 (`camelCase`) - 前端。
  - 类名: 大驼峰 (`PascalCase`)。
  - 文件名: 后端使用 `snake_case`，前端 Vue 组件使用 `PascalCase`，普通 JS/TS 文件使用 `camelCase`。

## 6. 后端开发规范
- **代码风格**: 使用 **Ruff** 进行代码检查和格式化。单行长度限制为 120 字符。
- **分层架构**: 
  - `routers`: 负责 HTTP 请求的接收与响应，不包含复杂业务逻辑。
  - `services`: 处理核心业务逻辑，调用 `repositories` 和 `agents`。
  - `repositories`: 负责数据持久化操作，屏蔽底层数据库细节。
  - `models`: 定义 Pydantic Schema (用于 API) 和 SQLAlchemy Models (用于数据库)。
- **异步编程**: 优先使用 `async/await`，避免在主线程中执行长时间阻塞操作。
- **错误处理**: 使用 FastAPI 的 `HTTPException` 抛出标准错误，确保前端能收到明确的状态码和消息。
- **日志**: 使用 `loguru` 进行日志记录，避免使用 `print`。

## 7. 前端开发规范
- **代码风格**: 遵循 ESLint 和 Prettier 配置。
- **组件化**: 优先使用组合式 API (`<script setup>`)。
- **状态管理**: 业务全局状态使用 Pinia 存储，局部状态保留在组件内。
- **UI 框架**: 统一使用 Ant Design Vue 组件库。
- **数据可视化**: 关系图谱使用 AntV G6 或 Sigma.js，统计图表使用 ECharts。
- **API 调用**: 所有接口请求应封装在 `src/apis/` 下，通过统一的 Axios 实例发出。

## 8. 运行与维护
- **启动环境**: `make up` (Docker) 或 `make up-lite` (轻量化模式)。
- **格式化代码**: `make format`。
- **依赖更新**:
  - 后端: `cd backend && uv add <package>`
  - 前端: `cd web && pnpm add <package>`
