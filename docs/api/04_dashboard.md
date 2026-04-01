# 仪表盘统计 API

路由前缀：`/api/dashboard`

> 本模块全部接口需要管理员权限。

---

## 1. GET /stats

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `total_conversations` | int | 对话总数 |
| `active_conversations` | int | 活跃对话数 |
| `total_messages` | int | 消息总数 |
| `total_users` | int | 用户总数 |
| `feedback_stats` | object | 反馈统计，如 `total_feedbacks`、`satisfaction_rate` |

---

## 2. GET /stats/users

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `total_users` | int | 总用户数 |
| `active_users_24h` | int | 24 小时活跃用户数 |
| `active_users_30d` | int | 30 天活跃用户数 |
| `daily_active_users` | array | 最近 7 天活跃趋势，元素形如 `{date, active_users}` |

---

## 3. GET /stats/tools

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `total_calls` | int | 工具调用总数 |
| `successful_calls` | int | 成功调用数 |
| `failed_calls` | int | 失败调用数 |
| `success_rate` | float | 成功率 |
| `most_used_tools` | array | 最常用工具列表 |
| `tool_error_distribution` | object | 错误分布 |
| `daily_tool_calls` | array | 近 7 日趋势 |

---

## 4. GET /stats/knowledge

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `total_databases` | int | 知识库总数 |
| `total_files` | int | 文件总数 |
| `total_nodes` | int | 图谱/节点总量 |
| `total_storage_size` | int | 存储总大小（字节） |
| `databases_by_type` | object | 按类型统计的知识库数 |
| `file_type_distribution` | object | 文件类型分布 |

---

## 5. GET /stats/agents

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `total_agents` | int | 智能体总数 |
| `agent_conversation_counts` | array | 每个智能体的会话数 |
| `agent_satisfaction_rates` | array | 每个智能体的满意度 |
| `agent_tool_usage` | array | 每个智能体的工具使用次数 |
| `top_performing_agents` | array | 表现最好的智能体 |

---

## 6. GET /stats/calls/timeseries

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `type` | string | 否 | `models` / `agents` / `tokens` / `tools` |
| `time_range` | string | 否 | `14hours` / `14days` / `14weeks` |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `data` | array | 时间序列数据，元素形如 `{date, data, total}` |
| `categories` | array[string] | 分类列表 |
| `total_count` | int | 总计数 |
| `average_count` | float | 平均值 |
| `peak_count` | int | 峰值 |
| `peak_date` | string | 峰值日期 |

---

## 7. GET /conversations

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `user_id` | string | 否 | 用户 ID |
| `agent_id` | string | 否 | 智能体 ID |
| `status` | string | 否 | 对话状态 |
| `limit` | int | 否 | 返回数量 |
| `offset` | int | 否 | 分页偏移 |

### 响应字段（ConversationListItem[]）

| 字段 | 类型 | 说明 |
|---|---|---|
| `thread_id` | string | 线程 ID |
| `user_id` | string | 用户 ID |
| `agent_id` | string | 智能体 ID |
| `title` | string | 标题 |
| `status` | string | 状态 |
| `message_count` | int | 消息数 |
| `created_at` | string | 创建时间 |
| `updated_at` | string | 更新时间 |

---

## 8. GET /conversations/{thread_id}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `thread_id` | string | 是 | 对话线程 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `thread_id` | string | 对话线程 ID |
| `user_id` | string | 用户 ID |
| `agent_id` | string | 智能体 ID |
| `title` | string | 标题 |
| `status` | string | 状态 |
| `message_count` | int | 消息总数 |
| `created_at` | string | 创建时间 |
| `updated_at` | string | 更新时间 |
| `total_tokens` | int | Token 总数 |
| `messages` | array | 消息列表 |

---

## 9. GET /feedbacks

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `rating` | string | 否 | `like` / `dislike` |
| `agent_id` | string | 否 | 智能体 ID |

### 响应字段

每项通常包含：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | int | 反馈 ID |
| `user_id` | string | 用户 ID |
| `username` | string | 用户名 |
| `avatar` | string\|null | 用户头像 |
| `rating` | string | 反馈评分 |
| `reason` | string\|null | 原因 |
| `created_at` | string | 创建时间 |
| `message_content` | string | 消息内容 |
| `conversation_title` | string | 对话标题 |
| `agent_id` | string | 智能体 ID |
