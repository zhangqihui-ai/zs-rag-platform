# 对话与智能体 API

路由前缀：`/api/chat`

---

## 1. GET /default_agent

**权限：** 需登录

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `default_agent_id` | string | 当前默认智能体 ID |

---

## 2. POST /set_default_agent

**权限：** 管理员

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `agent_id` | string | 是 | 要设为默认的智能体 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `default_agent_id` | string | 当前默认智能体 ID |

---

## 3. GET /agent

**权限：** 需登录

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `agents` | array | 智能体信息列表，每项通常含 `id`、`name`、`description` 等 |

---

## 4. GET /agent/{agent_id}

**权限：** 需登录

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `agent_id` | string | 是 | 智能体 ID |

### 响应字段

返回单个智能体完整信息 dict，通常包含：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 智能体 ID |
| `name` | string | 名称 |
| `description` | string | 描述 |
| `configurable_items` | array | 可配置项列表 |

---

## 5. GET /agent/{agent_id}/configs

**权限：** 需登录

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `agent_id` | string | 是 | 智能体 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `configs` | array | 配置列表 |

每项通常含：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | int | 配置 ID |
| `name` | string | 配置名称 |
| `description` | string\|null | 配置描述 |
| `icon` | string\|null | 图标 |
| `pics` | array[string] | 图片列表 |
| `examples` | array[string] | 示例问题 |
| `is_default` | bool | 是否默认 |

---

## 6. GET /agent/{agent_id}/configs/{config_id}

**权限：** 需登录

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `agent_id` | string | 是 | 智能体 ID |
| `config_id` | int | 是 | 配置 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `config` | object | 完整配置对象，通常含 `name`、`description`、`config_json` 等 |

---

## 7. POST /agent/{agent_id}/configs

**权限：** 管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `agent_id` | string | 是 | 智能体 ID |

### 请求字段（AgentConfigCreate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 配置名称 |
| `description` | string\|null | 否 | 配置描述 |
| `icon` | string\|null | 否 | 图标 |
| `pics` | array[string]\|null | 否 | 图片列表 |
| `examples` | array[string]\|null | 否 | 示例问题 |
| `config_json` | object\|null | 否 | 配置详情 |
| `set_default` | bool | 否 | 是否设为默认 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `config` | object | 创建后的完整配置 |

---

## 8. PUT /agent/{agent_id}/configs/{config_id}

**权限：** 管理员

### 请求字段（AgentConfigUpdate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string\|null | 否 | 配置名称 |
| `description` | string\|null | 否 | 配置描述 |
| `icon` | string\|null | 否 | 图标 |
| `pics` | array[string]\|null | 否 | 图片列表 |
| `examples` | array[string]\|null | 否 | 示例问题 |
| `config_json` | object\|null | 否 | 配置详情 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `config` | object | 更新后的完整配置 |

---

## 9. POST /agent/{agent_id}/configs/{config_id}/set_default

**权限：** 管理员

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `config` | object | 更新后的配置对象 |

---

## 10. DELETE /agent/{agent_id}/configs/{config_id}

**权限：** 管理员

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |

---

## 11. POST /agent

**权限：** 需登录

### 请求字段（AgentChatRequest）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `query` | string | 是 | 用户输入 |
| `agent_config_id` | int | 是 | 智能体配置 ID |
| `thread_id` | string\|null | 否 | 对话线程 ID，不传则可新建 |
| `meta` | object | 否 | 附加元数据 |
| `image_content` | string\|null | 否 | 图片 base64 内容 |

### 响应

- `StreamingResponse`
- 用于实时流式返回消息、工具调用、审批事件等

---

## 12. POST /agent/sync

**权限：** 需登录

### 请求字段

同 `POST /agent`

### 响应

返回一次性完整结果 dict。

---

## 13. POST /call

**权限：** 需登录

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `query` | string | 是 | 用户问题 |
| `meta` | object\|null | 否 | 模型选择等附加信息 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `response` | string | 模型返回文本 |
| `request_id` | string | 请求追踪 ID |

---

## 14. POST /runs

**权限：** 需登录

### 请求字段（AgentRunCreate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `query` | string | 是 | 用户输入 |
| `agent_config_id` | int | 是 | 智能体配置 ID |
| `thread_id` | string | 是 | 对话线程 ID |
| `meta` | object | 否 | 附加元数据 |
| `image_content` | string\|null | 否 | 图片 base64 内容 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `run_id` | string | Run ID |
| `thread_id` | string | 线程 ID |
| `status` | string | 初始状态 |
| `request_id` | string | 请求 ID |
| `stream_url` | string | SSE 事件流地址 |

---

## 15. GET /runs/{run_id}

**权限：** 需登录

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `run` | object | Run 完整信息 |

---

## 16. POST /runs/{run_id}/cancel

**权限：** 需登录

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `run` | object\|null | 取消后的 Run 信息 |

---

## 17. GET /runs/{run_id}/events

**权限：** 需登录  
**响应类型：** `text/event-stream`

### Query 参数

| 字段 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `after_seq` | string | 否 | `0` | 从该序列号之后开始拉取 |

### 事件字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `run_id` | string | Run ID |
| `seq` | string | 事件序列号 |
| `event_type` | string | 事件类型 |
| `payload` | object | 事件内容 |
| `ts` | string\|null | 时间戳 |

---

## 18. GET /models

**权限：** 管理员

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `model_provider` | string | 是 | 模型提供商 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `models` | any | 提供商模型列表 |

---

## 19. POST /models/update

**权限：** 管理员

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `model_provider` | string | 是 | 模型提供商 |
| `model_names` | array[string] | 是 | 模型名称列表 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `models` | array[string] | 更新后的模型名列表 |

---

## 20. POST /thread

**权限：** 需登录

### 请求字段（ThreadCreate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `agent_id` | string | 是 | 智能体 ID |
| `title` | string\|null | 否 | 对话标题 |
| `metadata` | object\|null | 否 | 附加元数据 |

### 响应字段（ThreadResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 线程 ID |
| `user_id` | string | 用户 ID |
| `agent_id` | string | 智能体 ID |
| `title` | string\|null | 标题 |
| `is_pinned` | bool | 是否置顶 |
| `created_at` | string | 创建时间 |
| `updated_at` | string | 更新时间 |
| `metadata` | object | 附加元数据 |

---

## 21. GET /threads

**权限：** 需登录

### Query 参数

| 字段 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `agent_id` | string\|null | 否 | - | 按智能体过滤 |
| `limit` | int | 否 | `100` | 返回条数 |
| `offset` | int | 否 | `0` | 分页偏移 |

### 响应字段

返回 `ThreadResponse[]` 数组。

---

## 22. GET /thread/{thread_id}/history

**权限：** 需登录

### 响应

返回线程历史消息列表，包含消息内容及反馈状态。

---

## 23. GET /thread/{thread_id}/state

**权限：** 需登录

### 响应

返回线程当前状态，通常包含 `todos`、`files`、`artifacts` 等状态字段。

---

## 24. GET /thread/{thread_id}/active_run

**权限：** 需登录

### 响应

返回当前线程活跃 Run 信息，无活跃任务时可能为空。

---

## 25. POST /thread/{thread_id}/resume

**权限：** 需登录

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `approved` | bool\|null | 条件必填 | 审批结果 |
| `answer` | object\|null | 条件必填 | 问答式恢复答案 |
| `config` | object | 否 | 附加配置 |

> `approved` 与 `answer` 至少提供一个。

### 响应

返回流式 `StreamingResponse`。

---

## 26. PUT /thread/{thread_id}

**权限：** 需登录

### 请求字段（ThreadUpdate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `title` | string\|null | 否 | 新标题 |
| `is_pinned` | bool\|null | 否 | 是否置顶 |

### 响应字段

返回 `ThreadResponse`。

---

## 27. DELETE /thread/{thread_id}

**权限：** 需登录

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | 删除结果说明 |

---

## 28. POST /thread/{thread_id}/attachments

**权限：** 需登录  
**提交方式：** `multipart/form-data`

### Form 字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file` | UploadFile | 是 | 附件文件，最大 5MB |

### 响应字段（AttachmentResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `file_id` | string | 附件 ID |
| `file_name` | string | 文件名 |
| `file_type` | string\|null | MIME 类型 |
| `file_size` | int | 文件大小 |
| `status` | string | 上传/解析状态 |
| `uploaded_at` | string | 上传时间 |
| `path` | string | 虚拟路径 |
| `artifact_url` | string\|null | 可访问 URL |
| `original_path` | string\|null | 原始路径 |
| `original_artifact_url` | string\|null | 原始文件访问 URL |
| `minio_url` | string\|null | MinIO URL |

---

## 29. GET /thread/{thread_id}/attachments

**权限：** 需登录

### 响应字段（AttachmentListResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `attachments` | array | 附件列表，每项同 `AttachmentResponse` |
| `limits.allowed_extensions` | array[string] | 允许的扩展名 |
| `limits.max_size_bytes` | int | 最大大小 |

---

## 30. DELETE /thread/{thread_id}/attachments/{file_id}

**权限：** 需登录

### 响应

通常返回删除成功消息或空 dict。

---

## 31. GET /thread/{thread_id}/files

**权限：** 需登录

### Query 参数

| 字段 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `path` | string | 否 | `/home/gem/user-data` | 目录路径 |
| `recursive` | bool | 否 | `false` | 是否递归 |

### 响应字段（ThreadFileListResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `path` | string | 当前目录 |
| `files` | array | 文件条目列表 |

文件条目字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `path` | string | 文件完整路径 |
| `name` | string | 名称 |
| `is_dir` | bool | 是否目录 |
| `size` | int | 大小 |
| `modified_at` | string\|null | 修改时间 |
| `artifact_url` | string\|null | 下载地址 |

---

## 32. GET /thread/{thread_id}/files/content

**权限：** 需登录

### Query 参数

| 字段 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `path` | string | 是 | - | 文件路径 |
| `offset` | int | 否 | `0` | 起始行 |
| `limit` | int | 否 | `2000` | 最大读取行数 |

### 响应字段（ThreadFileContentResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `path` | string | 文件路径 |
| `content` | array[string] | 按行分割内容 |
| `offset` | int | 起始行 |
| `limit` | int | 行数限制 |
| `total_lines` | int | 文件总行数 |
| `artifact_url` | string | 文件访问 URL |

---

## 33. GET /thread/{thread_id}/artifacts/{path:path}

**权限：** 需登录

### Query 参数

| 字段 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `download` | bool | 否 | `false` | 是否以附件形式下载 |

### 响应

返回 `FileResponse` 文件流。

---

## 34. POST /message/{message_id}/feedback

**权限：** 需登录

### 请求字段（MessageFeedbackRequest）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `rating` | string | 是 | `like` / `dislike` |
| `reason` | string\|null | 否 | 反馈原因 |

### 响应字段（MessageFeedbackResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | int | 反馈 ID |
| `message_id` | int | 消息 ID |
| `rating` | string | 评分 |
| `reason` | string\|null | 原因 |
| `created_at` | string | 创建时间 |

---

## 35. GET /message/{message_id}/feedback

**权限：** 需登录

### 响应

返回该消息的反馈记录，无记录时可能为空。

---

## 36. POST /image/upload

**权限：** 需登录  
**提交方式：** `multipart/form-data`

### Form 字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file` | UploadFile | 是 | 图片文件，最大 10MB |

### 响应字段（ImageUploadResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `image_content` | string\|null | base64 图片内容 |
| `thumbnail_content` | string\|null | 缩略图 base64 |
| `width` | int\|null | 宽度 |
| `height` | int\|null | 高度 |
| `format` | string\|null | 图片格式 |
| `mime_type` | string\|null | MIME 类型 |
| `size_bytes` | int\|null | 文件大小 |
| `error` | string\|null | 错误信息 |
