# 思维导图 API

路由前缀：`/api/mindmap`

> 本模块仅在**非 LITE 模式**下可用，且全部接口需要管理员权限。

---

## 1. GET /databases

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `databases` | array | 知识库概览列表 |
| `total` | int | 总数 |

`databases[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `db_id` | string | 知识库 ID |
| `name` | string | 名称 |
| `description` | string | 描述 |
| `kb_type` | string | 类型 |
| `file_count` | int | 文件数 |

---

## 2. GET /databases/{db_id}/files

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `db_id` | string | 知识库 ID |
| `db_name` | string | 知识库名称 |
| `files` | array | 文件列表 |
| `total` | int | 文件总数 |

`files[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `file_id` | string | 文件 ID |
| `filename` | string | 文件名 |
| `type` | string | 文件类型 |
| `status` | string | 文件状态 |
| `created_at` | string | 创建时间 |

---

## 3. GET /database/{db_id}

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `mindmap` | object\|null | 已保存的导图树结构 |
| `db_id` | string | 知识库 ID |
| `db_name` | string | 知识库名称 |

---

## 4. POST /generate

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `db_id` | string | 是 | 知识库 ID |
| `file_ids` | array[string] | 否 | 限定文件范围 |
| `user_prompt` | string | 否 | 附加生成提示 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `mindmap` | object | 导图树结构 |
| `db_id` | string | 知识库 ID |
| `db_name` | string | 名称 |
| `file_count` | int | 实际参与生成文件数 |
| `original_file_count` | int | 原始文件数 |
| `truncated` | bool | 是否被截断 |

`mindmap` 节点结构：

| 字段 | 类型 | 说明 |
|---|---|---|
| `content` | string | 节点标题 |
| `children` | array | 子节点列表 |
