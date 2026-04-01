# MCP 服务器管理 API

路由前缀：`/api/system/mcp-servers`

> 本模块全部接口需要管理员权限。

---

## 1. GET /

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 操作是否成功 |
| `data` | array | MCP 服务器列表 |

`data[]` 主要字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | string | 服务器名称 |
| `transport` | string | `sse` / `streamable_http` / `stdio` |
| `url` | string\|null | 服务 URL |
| `command` | string\|null | stdio 模式命令 |
| `args` | array | 命令参数 |
| `env` | object | 环境变量 |
| `description` | string\|null | 描述 |
| `headers` | object | HTTP 请求头 |
| `timeout` | int\|null | 超时秒数 |
| `sse_read_timeout` | int\|null | SSE 读取超时 |
| `tags` | array[string] | 标签 |
| `icon` | string\|null | 图标 |
| `enabled` | bool | 是否启用 |
| `disabled_tools` | array[string] | 禁用工具列表 |
| `created_by` | string\|null | 创建者 |
| `created_at` | string\|null | 创建时间 |

---

## 2. POST /

### 请求字段（CreateMcpServerRequest）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |
| `transport` | string | 是 | `sse` / `streamable_http` / `stdio` |
| `url` | string\|null | 否 | URL 模式必填 |
| `command` | string\|null | 否 | stdio 模式必填 |
| `args` | array | 否 | 命令参数 |
| `env` | object | 否 | 环境变量 |
| `description` | string\|null | 否 | 描述 |
| `headers` | object | 否 | 请求头 |
| `timeout` | int\|null | 否 | 超时时间 |
| `sse_read_timeout` | int\|null | 否 | SSE 读取超时 |
| `tags` | array[string]\|null | 否 | 标签 |
| `icon` | string\|null | 否 | 图标 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 创建成功标志 |
| `data` | object | 新建的 MCP 服务器对象 |

---

## 3. GET /{name}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | object | MCP 服务器对象 |

---

## 4. PUT /{name}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |

### 请求字段（UpdateMcpServerRequest）

字段与创建接口一致，但全部可选。

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 更新成功标志 |
| `data` | object | 更新后的服务器对象 |

---

## 5. DELETE /{name}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |
| `message` | string | 删除结果说明 |

---

## 6. POST /{name}/test

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 测试是否成功 |
| `message` | string | 测试结果说明 |
| `tool_count` | int | 发现的工具数量 |

---

## 7. PUT /{name}/status

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `enabled` | bool | 是 | 是否启用 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 操作结果 |
| `enabled` | bool | 新状态 |
| `data` | object | 更新后的服务器对象 |
| `message` | string | 状态切换说明 |

---

## 8. GET /{name}/tools

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | array | 工具列表 |
| `total` | int | 工具总数 |

`data[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | string | 工具名称 |
| `id` | string | 工具 ID |
| `description` | string\|null | 工具描述 |
| `enabled` | bool | 是否启用 |
| `parameters` | object | 参数定义 |
| `required` | array[string] | 必填参数列表 |

---

## 9. POST /{name}/tools/refresh

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 刷新成功标志 |
| `message` | string | 刷新说明 |
| `tool_count` | int | 工具总数 |
| `enabled_count` | int | 启用数 |
| `disabled_count` | int | 禁用数 |

---

## 10. PUT /{name}/tools/{tool_name}/toggle

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 服务器名称 |
| `tool_name` | string | 是 | 工具名称 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 切换是否成功 |
| `tool_name` | string | 工具名 |
| `enabled` | bool | 新状态 |
| `message` | string | 状态切换说明 |
