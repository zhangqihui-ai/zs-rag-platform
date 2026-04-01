# 子智能体管理 API

路由前缀：`/api/system/subagents`

> 本模块全部接口需要管理员权限。

---

## 1. GET /

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | array | SubAgent 列表 |

`data[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | string | 唯一标识 |
| `description` | string | 描述 |
| `system_prompt` | string | 系统提示词 |
| `tools` | array[string] | 工具列表 |
| `model` | string\|null | 模型覆盖 |
| `enabled` | bool | 是否启用 |
| `is_builtin` | bool | 是否内置 |
| `created_by` | string\|null | 创建者 |
| `updated_by` | string\|null | 更新者 |
| `created_at` | string\|null | 创建时间 |
| `updated_at` | string\|null | 更新时间 |

---

## 2. GET /{name}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | SubAgent 唯一标识 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | object | 单个 SubAgent 对象 |

---

## 3. POST /

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 唯一标识 |
| `description` | string | 是 | 描述 |
| `system_prompt` | string | 是 | 系统提示词 |
| `tools` | array[string]\|null | 否 | 工具列表 |
| `model` | string\|null | 否 | 模型覆盖 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 创建成功标志 |
| `data` | object | 新建的 SubAgent |

---

## 4. PUT /{name}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | SubAgent 唯一标识 |

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `description` | string\|null | 否 | 描述 |
| `system_prompt` | string\|null | 否 | 系统提示词 |
| `tools` | array[string]\|null | 否 | 工具列表 |
| `model` | string\|null | 否 | 模型覆盖 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 更新成功标志 |
| `data` | object | 更新后的 SubAgent |

---

## 5. DELETE /{name}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | SubAgent 唯一标识 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |

---

## 6. PUT /{name}/status

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | SubAgent 唯一标识 |

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `enabled` | bool | 是 | 是否启用 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 操作结果 |
| `data` | object | 更新后的 SubAgent |
| `message` | string | 状态变更说明 |
