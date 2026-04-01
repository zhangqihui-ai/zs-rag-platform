# 后台任务 API

路由前缀：`/api/tasks`

> 本模块全部接口需要管理员权限。

---

## 1. GET /

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `status` | string | 否 | 任务状态，如 `pending` / `running` / `success` / `failed` / `cancelled` |
| `limit` | int | 否 | 返回条数，通常 1-100 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `tasks` | array | 任务列表 |
| `summary` | object | 汇总统计 |

`tasks[]` 主要字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 任务 ID |
| `name` | string | 任务名称 |
| `type` | string | 任务类型 |
| `status` | string | 当前状态 |
| `progress` | float | 进度百分比 |
| `message` | string\|null | 状态消息 |
| `created_at` | string | 创建时间 |
| `updated_at` | string | 更新时间 |
| `started_at` | string\|null | 开始时间 |
| `completed_at` | string\|null | 完成时间 |
| `cancel_requested` | bool | 是否请求取消 |

---

## 2. GET /{task_id}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `task_id` | string | 是 | 任务 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `task` | object | 完整任务对象，通常比列表接口多 `payload`、`result` 等字段 |

---

## 3. POST /{task_id}/cancel

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `task_id` | string | 是 | 任务 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `task_id` | string | 任务 ID |
| `status` | string | 新状态，通常为 `cancelled` |

---

## 4. DELETE /{task_id}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `task_id` | string | 是 | 任务 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `task_id` | string | 任务 ID |
| `status` | string | 删除结果状态 |
