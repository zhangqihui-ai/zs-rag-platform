# API Key 管理 API

路由前缀：`/api/apikey`

---

## 1. GET /

**权限：** 需登录

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `skip` | int | 否 | 分页偏移 |
| `limit` | int | 否 | 返回条数 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `api_keys` | array | API Key 列表 |
| `total` | int | 总数 |

`api_keys[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | int | API Key ID |
| `key_prefix` | string | 密钥前缀 |
| `name` | string | 名称 |
| `user_id` | int\|null | 用户 ID |
| `department_id` | int\|null | 部门 ID |
| `expires_at` | string\|null | 过期时间 |
| `is_enabled` | bool | 是否启用 |
| `last_used_at` | string\|null | 最后使用时间 |
| `created_by` | string\|null | 创建者 |
| `created_at` | string\|null | 创建时间 |

---

## 2. POST /

**权限：** 需登录

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 密钥名称 |
| `user_id` | int\|null | 否 | 关联用户 ID |
| `department_id` | int\|null | 否 | 关联部门 ID |
| `expires_at` | string\|null | 否 | 过期时间 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `api_key` | object | 新建 API Key 对象 |
| `secret` | string | 完整密钥，仅此处返回一次 |

---

## 3. GET /{api_key_id}

**权限：** 需登录

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `api_key_id` | int | 是 | API Key ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `api_key` | object | API Key 对象 |

---

## 4. PUT /{api_key_id}

**权限：** 需登录

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `api_key_id` | int | 是 | API Key ID |

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string\|null | 否 | 名称 |
| `expires_at` | string\|null | 否 | 过期时间 |
| `is_enabled` | bool\|null | 否 | 是否启用 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `api_key` | object | 更新后的 API Key 对象 |

---

## 5. DELETE /{api_key_id}

**权限：** 需登录

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `api_key_id` | int | 是 | API Key ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |

---

## 6. POST /{api_key_id}/regenerate

**权限：** 需登录

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `api_key_id` | int | 是 | API Key ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `api_key` | object | 更新后的 API Key 对象 |
| `secret` | string | 新的完整密钥，仅此处返回一次 |
