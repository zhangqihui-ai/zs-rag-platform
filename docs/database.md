# 数据库模型文档 (Database Schema)

本工程使用 PostgreSQL 存储业务数据、对话记录、知识库元数据等信息。所有表均通过 SQLAlchemy ORM 进行定义。

## 1. 用户与权限 (User & Auth)
管理用户账号、部门架构及 API 访问密钥。

### departments (部门表)
- `id`: Integer, 主键, 自增
- `name`: String(50), 部门名称, 唯一, 索引
- `description`: String(255), 部门描述
- `created_at`: DateTime, 创建时间

### users (用户表)
- `id`: Integer, 主键, 自增
- `username`: String, 显示名称, 唯一, 索引
- `user_id`: String, 登录 ID, 唯一, 索引
- `phone_number`: String, 手机号, 唯一, 索引
- `avatar`: String, 头像 URL
- `password_hash`: String, 密码哈希
- `role`: String, 角色 (superadmin, admin, user)
- `department_id`: Integer, 外键 (departments.id)
- `created_at`: DateTime, 创建时间
- `last_login`: DateTime, 最后登录时间
- `login_failed_count`: Integer, 登录失败次数
- `last_failed_login`: DateTime, 最后一次失败时间
- `login_locked_until`: DateTime, 锁定截止时间
- `is_deleted`: Integer, 软删除标识 (0=否, 1=是)
- `deleted_at`: DateTime, 删除时间

### api_keys (API 密钥表)
- `id`: Integer, 主键, 自增
- `key_hash`: String(64), Key 哈希值, 唯一, 索引
- `key_prefix`: String(16), Key 前缀
- `name`: String(100), 密钥名称
- `user_id`: Integer, 外键 (users.id)
- `department_id`: Integer, 外键 (departments.id)
- `expires_at`: DateTime, 过期时间
- `is_enabled`: Boolean, 是否启用
- `last_used_at`: DateTime, 最后使用时间
- `created_by`: String(64), 创建人
- `created_at`: DateTime, 创建时间

### operation_logs (操作日志表)
- `id`: Integer, 主键, 自增
- `user_id`: Integer, 外键 (users.id)
- `operation`: String, 操作类型
- `details`: Text, 详细信息
- `ip_address`: String, IP 地址
- `timestamp`: DateTime, 记录时间

---

## 2. 智能体与技能 (Agent & Skill)
管理智能体配置、技能元数据及模型供应商。

### agent_configs (智能体配置表)
- `id`: Integer, 主键, 自增
- `department_id`: Integer, 外键 (departments.id), 索引
- `agent_id`: String(64), 智能体类型 ID, 索引
- `name`: String(100), 配置名称
- `description`: String(255), 配置描述
- `icon`: String(255), 图标
- `pics`: JSON, 图片列表
- `examples`: JSON, 示例问题
- `config_json`: JSON, 详细配置参数
- `is_default`: Boolean, 是否为该部门的默认配置
- `created_by`: String(64), 创建人
- `updated_by`: String(64), 修改人
- `created_at`: DateTime, 创建时间
- `updated_at`: DateTime, 更新时间

### skills (技能元数据表)
- `id`: Integer, 主键, 自增
- `slug`: String(128), 技能唯一标识, 唯一, 索引
- `name`: String(128), 技能名称
- `description`: Text, 技能描述
- `tool_dependencies`: JSON, 依赖的工具列表
- `mcp_dependencies`: JSON, 依赖的 MCP 服务
- `skill_dependencies`: JSON, 依赖的其他技能
- `dir_path`: String(512), 技能代码路径
- `version`: String(64), 版本号
- `is_builtin`: Boolean, 是否为内置技能
- `content_hash`: String(128), 内容哈希
- `created_at`: DateTime, 创建时间
- `updated_at`: DateTime, 更新时间

### subagents (子智能体配置表)
- `name`: String(128), 主键, 唯一标识
- `description`: Text, 描述
- `system_prompt`: Text, 系统提示词
- `tools`: JSON, 绑定的工具列表
- `model`: String(128), 绑定的模型名称
- `enabled`: Boolean, 是否启用
- `is_builtin`: Boolean, 是否内置
- `created_at`: DateTime, 创建时间
- `updated_at`: DateTime, 更新时间

### mcp_servers (MCP 服务器配置表)
- `name`: String(100), 主键, 服务器名称
- `description`: String(500), 描述
- `transport`: String(20), 传输类型 (sse/stdio)
- `url`: String(500), SSE 链接地址
- `command`: String(500), Stdio 命令
- `args`: JSON, 命令参数
- `env`: JSON, 环境变量
- `headers`: JSON, HTTP 请求头
- `enabled`: Integer, 是否启用 (1/0)
- `created_at`: DateTime, 创建时间
- `updated_at`: DateTime, 更新时间

### model_provider_configs (模型提供商配置表)
- `provider_id`: String(128), 主键, 提供商标识
- `name`: String(255), 显示名称
- `url`: String(1024), 文档地址
- `base_url`: String(1024), API 基础地址
- `default_model`: String(255), 默认模型
- `env`: String(128), API Key 对应的环境变量名
- `api_key_encrypted`: Text, 加密后的 API Key
- `models`: JSON, 支持的模型列表
- `custom`: Boolean, 是否为自定义供应商
- `is_system_default`: Boolean, 是否系统默认

---

## 3. 对话与运行 (Conversation & Run)
记录用户对话、消息内容、工具调用及运行任务。

### conversations (对话表)
- `id`: Integer, 主键, 自增
- `thread_id`: String(64), 线程 ID, 唯一, 索引
- `user_id`: String(64), 用户 ID, 索引
- `agent_id`: String(64), 智能体 ID, 索引
- `title`: String(255), 对话标题
- `status`: String(20), 状态 (active/archived/deleted)
- `is_pinned`: Boolean, 是否置顶, 索引
- `created_at`: DateTime, 创建时间
- `updated_at`: DateTime, 更新时间
- `extra_metadata`: JSON, 额外元数据

### messages (消息表)
- `id`: Integer, 主键, 自增
- `conversation_id`: Integer, 外键 (conversations.id), 索引
- `role`: String(20), 角色 (user/assistant/system/tool)
- `content`: Text, 消息内容
- `message_type`: String(30), 消息类型 (text/tool_call/tool_result)
- `created_at`: DateTime, 创建时间
- `token_count`: Integer, Token 消耗数
- `image_content`: Text, Base64 图片内容
- `extra_metadata`: JSON, 原始消息 Dump

### tool_calls (工具调用记录表)
- `id`: Integer, 主键, 自增
- `message_id`: Integer, 外键 (messages.id), 索引
- `langgraph_tool_call_id`: String(100), 引擎内部 ID
- `tool_name`: String(100), 工具名称
- `tool_input`: JSON, 输入参数
- `tool_output`: Text, 执行结果
- `status`: String(20), 状态 (pending/success/error)
- `error_message`: Text, 错误详情

### agent_runs (Agent 运行任务表)
- `id`: String(64), 主键, Run ID
- `thread_id`: String(64), 线程 ID, 索引
- `agent_id`: String(64), 智能体 ID, 索引
- `user_id`: String(64), 用户 ID, 索引
- `status`: String(32), 状态 (pending/running/completed/failed/cancelled)
- `request_id`: String(64), 幂等请求 ID, 唯一
- `input_payload`: JSON, 输入载荷
- `error_type`: String(64), 错误类型
- `error_message`: Text, 错误信息
- `started_at`: DateTime, 开始时间
- `finished_at`: DateTime, 完成时间

---

## 4. 知识库 (Knowledge Base)
管理知识库、文件及 RAG 相关配置。

### knowledge_bases (知识库表)
- `id`: Integer, 主键, 自增
- `db_id`: String(80), 唯一标识 ID, 唯一, 索引
- `name`: String(255), 知识库名称, 索引
- `description`: Text, 描述
- `kb_type`: String(32), 类型 (RAG/GraphRAG 等), 索引
- `embed_info`: JSON, 向量化模型配置
- `llm_info`: JSON, 关联的 LLM 配置
- `query_params`: JSON, 检索参数
- `created_at`: DateTime, 创建时间
- `updated_at`: DateTime, 更新时间

### knowledge_files (知识文件表)
- `id`: Integer, 主键, 自增
- `file_id`: String(64), 唯一文件 ID, 唯一, 索引
- `db_id`: String(80), 外键 (knowledge_bases.db_id)
- `filename`: String(512), 文件名
- `file_type`: String(64), 文件扩展名
- `path`: String(1024), 存储路径
- `minio_url`: String(1024), MinIO 访问链接
- `status`: String(32), 状态 (uploaded/parsing/success/error), 索引
- `content_hash`: String(128), 内容哈希, 索引
- `file_size`: BigInteger, 文件大小
- `is_folder`: Boolean, 是否为文件夹
- `error_message`: Text, 处理错误信息

---

## 5. 评估与通用任务 (Evaluation & Task)
管理 RAG 评估基准、结果及异步任务记录。

### evaluation_benchmarks (评估基准表)
- `benchmark_id`: String(64), 唯一标识, 索引
- `db_id`: String(80), 外键 (knowledge_bases.db_id)
- `name`: String(255), 基准名称
- `question_count`: Integer, 问题总数
- `has_gold_answers`: Boolean, 是否包含标准答案

### evaluation_results (评估结果汇总表)
- `task_id`: String(64), 主键, 任务 ID
- `db_id`: String(80), 外键 (knowledge_bases.db_id)
- `benchmark_id`: String(64), 关联基准 ID
- `status`: String(32), 状态 (running/completed), 索引
- `metrics`: JSON, 评估指标结果
- `overall_score`: Float, 综合得分
- `started_at`: DateTime, 开始时间

### tasks (通用任务记录表)
- `id`: String(32), 主键, 任务 ID
- `name`: String(255), 任务名称
- `type`: String(64), 任务类型, 索引
- `status`: String(32), 状态 (pending/running/completed/failed), 索引
- `progress`: Float, 进度 (0-1.0)
- `message`: Text, 进度消息
- `payload`: JSON, 任务参数
- `result`: JSON, 任务结果
- `error`: Text, 错误信息
- `created_at`: DateTime, 创建时间
- `completed_at`: DateTime, 完成时间
