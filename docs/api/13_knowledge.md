# 知识库管理 API

路由前缀：`/api/knowledge`

> 本模块仅在**非 LITE 模式**下可用。

---

## 1. POST /databases

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `database_name` | string | 是 | 知识库名称 |
| `description` | string | 是 | 描述 |
| `embed_model_name` | string | 是 | Embedding 模型名称 |
| `kb_type` | string | 否 | `milvus` / `lightrag`，默认 `lightrag` |
| `additional_params` | object | 否 | 扩展参数，如 `chunk_size`、`chunk_overlap`、`chunk_preset_id`、`chunk_parser_config` |
| `llm_info` | object | 否 | LightRAG 等场景下的 LLM 配置 |
| `share_config` | object | 否 | 共享配置 |

### 响应字段

主要返回知识库对象：

| 字段 | 类型 | 说明 |
|---|---|---|
| `db_id` | string | 知识库 ID |
| `name` | string | 名称 |
| `description` | string | 描述 |
| `kb_type` | string | 类型 |
| `embed_info` | object | Embedding 模型配置 |
| `llm_info` | object | LLM 配置 |
| `share_config` | object | 共享配置 |
| `additional_params` | object | 扩展参数 |
| `created_at` | string | 创建时间 |
| `updated_at` | string | 更新时间 |

---

## 2. PUT /databases/{db_id}

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `db_id` | string | 是 | 知识库 ID |

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 新名称 |
| `description` | string | 是 | 新描述 |
| `llm_info` | object | 否 | 新 LLM 配置 |
| `additional_params` | object | 否 | 新扩展参数 |
| `share_config` | object | 否 | 新共享配置 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | 更新结果 |
| `database` | object | 更新后的知识库对象 |

---

## 3. GET /databases/{db_id}/export

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `format` | string | 否 | `csv` / `xlsx` / `md` / `txt` |
| `include_vectors` | bool | 否 | 是否包含向量数据 |

### 响应

返回导出文件流。

---

## 4. POST /databases/{db_id}/documents

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `items` | array[string] | 是 | 文件路径列表 |
| `params` | object | 是 | 文档处理参数 |

`params` 常见字段：

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `content_type` | string | 否 | 内容类型，默认 `file` |
| `auto_index` | bool | 否 | 是否自动入库 |
| `chunk_size` | int | 否 | 分块大小 |
| `chunk_overlap` | int | 否 | 分块重叠 |
| `qa_separator` | string | 否 | QA 分隔符 |
| `chunk_preset_id` | string | 否 | 分块预设 |
| `chunk_parser_config` | object | 否 | 分块解析器配置 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | 任务提交提示 |
| `status` | string | 一般为 `queued` |
| `task_id` | string | 后台任务 ID |

---

## 5. POST /databases/{db_id}/documents/parse

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file_ids` | array[string] | 是 | 文件 ID 列表 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | 提交结果 |
| `status` | string | `queued` |
| `task_id` | string | 后台任务 ID |

---

## 6. POST /databases/{db_id}/documents/index

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file_ids` | array[string] | 是 | 文件 ID 列表 |
| `params` | object | 否 | 入库参数 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | 提交结果 |
| `status` | string | `queued` |
| `task_id` | string | 后台任务 ID |

---

## 7. DELETE /databases/{db_id}/documents/batch

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file_ids` | array[string] | 是 | 文件/文件夹 ID 列表 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | 批量删除结果 |
| `deleted_count` | int | 删除数量 |
| `failed_items` | array | 失败项列表（部分失败时出现） |

---

## 8. POST /databases/{db_id}/query

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `query` | string | 是 | 查询语句 |
| `meta` | object | 是 | 检索元参数 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `result` | any | 查询结果 |
| `status` | string | `success` |

---

## 9. POST /databases/{db_id}/query-test

### 请求字段

同 `/query`

### 响应

直接返回调试用原始查询结果。

---

## 10. PUT /databases/{db_id}/query-params

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `params` | object | 是 | 待更新参数 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `data` | object | 更新后的参数 |

---

## 11. GET /databases/{db_id}/query-params

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `params` | object | 查询参数配置 |
| `message` | string | `success` |

---

## 12. POST /databases/{db_id}/sample-questions

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `count` | int | 否 | 生成问题数，默认 10 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `questions` | array[string] | 生成的问题列表 |
| `count` | int | 数量 |
| `db_id` | string | 知识库 ID |
| `db_name` | string | 知识库名称 |

---

## 13. GET /databases/{db_id}/sample-questions

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `questions` | array[string] | 已保存问题列表 |
| `count` | int | 数量 |
| `db_id` | string | 知识库 ID |

---

## 14. POST /databases/{db_id}/folders

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `folder_name` | string | 是 | 文件夹名称 |
| `parent_id` | string\|null | 否 | 父文件夹 ID |

---

## 15. PUT /databases/{db_id}/documents/{doc_id}/move

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `new_parent_id` | string\|null | 是 | 目标父文件夹 ID |

---

## 16. POST /files/upload

**提交方式：** `multipart/form-data`

### Form / Query 字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file` | UploadFile | 是 | 上传文件 |
| `db_id` | string | 否 | 知识库 ID |
| `allow_jsonl` | bool | 否 | 是否允许 `.jsonl` |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | 上传结果 |
| `file_path` | string | 文件 URL |
| `minio_path` | string | MinIO URL |
| `db_id` | string\|null | 知识库 ID |
| `content_hash` | string | 内容哈希 |
| `filename` | string | 文件名 |
| `original_filename` | string | 原始文件名 |
| `minio_filename` | string | 存储文件名 |
| `object_name` | string | MinIO 对象名 |
| `bucket_name` | string | 存储桶 |
| `same_name_files` | array | 同名文件列表 |
| `has_same_name` | bool | 是否有同名文件 |

---

## 17. POST /files/fetch-url

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `url` | string | 是 | 目标 URL |
| `db_id` | string\|null | 否 | 知识库 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `status` | string | `success` |
| `file_path` | string | MinIO URL |
| `minio_url` | string | 同上 |
| `content_hash` | string | 内容哈希 |
| `filename` | string | 文件名 |
| `final_url` | string | 最终 URL |
| `size` | int | 大小 |
| `has_same_name` | bool | 是否同名 |
| `same_name_files` | array | 同名文件列表 |

---

## 18. POST /generate-description

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 知识库名称 |
| `current_description` | string | 否 | 当前描述 |
| `file_list` | array[string] | 否 | 文件名列表 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `description` | string | AI 生成描述 |
| `status` | string | `success` |

---

## 当前支持类型

- `milvus`
- `lightrag`
