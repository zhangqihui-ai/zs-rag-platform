# zs-rag-platform API 文档

本目录按功能模块整理了 zs-rag-platform 的全部后端 API 接口。

## 模块索引

| 文件 | 模块 | 路由前缀 |
|---|---|---|
| [01_system.md](./01_system.md) | 系统配置与状态 | `/api/system` |
| [02_auth.md](./02_auth.md) | 认证与用户管理 | `/api/auth` |
| [03_chat.md](./03_chat.md) | 对话与智能体 | `/api/chat` |
| [04_dashboard.md](./04_dashboard.md) | 仪表盘统计 | `/api/dashboard` |
| [05_department.md](./05_department.md) | 部门管理 | `/api/departments` |
| [06_tasks.md](./06_tasks.md) | 后台任务 | `/api/tasks` |
| [07_mcp.md](./07_mcp.md) | MCP 服务器管理 | `/api/system/mcp-servers` |
| [08_skills.md](./08_skills.md) | Skills 技能管理 | `/api/system/skills` |
| [09_subagents.md](./09_subagents.md) | 子智能体管理 | `/api/system/subagents` |
| [10_tools.md](./10_tools.md) | 工具列表 | `/api/system/tools` |
| [11_apikey.md](./11_apikey.md) | API Key 管理 | `/api/apikey` |
| [12_viewer.md](./12_viewer.md) | Viewer 文件系统 | `/api/viewer/filesystem` |
| [13_knowledge.md](./13_knowledge.md) | 知识库管理 | `/api/knowledge` |
| [14_evaluation.md](./14_evaluation.md) | 知识库评估 | `/api/evaluation` |
| [15_mindmap.md](./15_mindmap.md) | 思维导图 | `/api/mindmap` |
| [16_graph.md](./16_graph.md) | 知识图谱 | `/api/graph` |

## 通用约定

### 认证

所有需要认证的接口均通过 HTTP Header 传递 Bearer Token：

```
Authorization: Bearer <access_token>
```

Token 通过 `POST /api/auth/token` 登录接口获取，也可使用 API Key 替换。

### 权限级别

| 级别 | 说明 |
|---|---|
| 公开 | 无需认证，任何人可访问 |
| 需登录 | 需要有效 Token，普通用户/管理员/超管均可 |
| 管理员 | 需要 `role = admin` 或 `superadmin` |
| 超级管理员 | 需要 `role = superadmin` |

### 错误码

| HTTP 状态码 | 说明 |
|---|---|
| 400 | 请求参数错误 |
| 401 | 未认证或 Token 失效 |
| 403 | 权限不足 |
| 404 | 资源不存在 |
| 422 | 请求体校验失败（Pydantic 模型不匹配）|
| 429 | 登录限速（触发登录失败保护）|
| 500 | 服务器内部错误 |

### 运行模式说明

部分接口仅在**非 LITE 模式**下可用（环境变量 `LITE_MODE` 未设置或为 `false`）：

- 知识库管理（`/api/knowledge`）
- 知识库评估（`/api/evaluation`）
- 思维导图（`/api/mindmap`）
- 知识图谱（`/api/graph`）
