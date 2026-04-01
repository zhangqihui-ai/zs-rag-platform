# 知识库评估 API

路由前缀：`/api/evaluation`

> 本模块仅在**非 LITE 模式**下可用，且全部接口需要管理员权限。

---

## 1. POST /databases/{db_id}/benchmarks/upload

**提交方式：** `multipart/form-data`

### Form 字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file` | UploadFile | 是 | `.jsonl` 基准文件 |
| `name` | string | 是 | 基准名称 |
| `description` | string | 否 | 基准描述 |

### JSONL 每行字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `query` | string | 是 | 测试问题 |
| `gold_chunk_ids` | array[string] | 否 | 标准 chunk ID |
| `gold_answer` | string | 否 | 标准答案 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `data.benchmark_id` | string | 基准 ID |
| `data.name` | string | 名称 |
| `data.description` | string | 描述 |
| `data.db_id` | string | 知识库 ID |
| `data.question_count` | int | 问题数 |
| `data.has_gold_chunks` | bool | 是否含检索标注 |
| `data.has_gold_answers` | bool | 是否含标准答案 |
| `data.created_by` | string | 创建者 |
| `data.created_at` | string | 创建时间 |

---

## 2. POST /databases/{db_id}/benchmarks/generate

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 否 | 基准名称 |
| `description` | string | 否 | 描述 |
| `count` | int | 否 | 题目数量 |
| `neighbors_count` | int | 否 | 邻近 chunk 数 |
| `embedding_model_id` | string | 否 | Embedding 模型 |
| `llm_model_spec` | string | 否 | LLM model spec |
| `llm_config` | object | 否 | LLM 配置 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `data.task_id` | string | 后台任务 ID |
| `data.message` | string | 提交说明 |

---

## 3. GET /databases/{db_id}/benchmarks/{benchmark_id}

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `page` | int | 否 | 页码 |
| `page_size` | int | 否 | 每页条数 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `data.benchmark_id` | string | 基准 ID |
| `data.name` | string | 名称 |
| `data.description` | string | 描述 |
| `data.db_id` | string | 知识库 ID |
| `data.question_count` | int | 问题数 |
| `data.has_gold_chunks` | bool | 是否带检索标注 |
| `data.has_gold_answers` | bool | 是否带标准答案 |
| `data.created_by` | string | 创建者 |
| `data.created_at` | string | 创建时间 |
| `data.updated_at` | string | 更新时间 |
| `data.questions` | array | 当前页问题列表 |
| `data.pagination` | object | 分页信息 |

---

## 4. POST /databases/{db_id}/run

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `benchmark_id` | string | 是 | 基准 ID |
| `model_config` | object | 否 | 评估模型配置 |

`model_config` 常见字段：

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `answer_llm` | string | 否 | 生成答案的模型 |
| `judge_llm` | string | 否 | 评分模型 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `data.task_id` | string | 评估任务 ID |

---

## 5. GET /databases/{db_id}/results/{task_id}

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `page` | int | 否 | 页码 |
| `page_size` | int | 否 | 每页条数 |
| `error_only` | bool | 否 | 仅返回错误项 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `success` |
| `data.task_id` | string | 任务 ID |
| `data.status` | string | 状态 |
| `data.started_at` | string | 开始时间 |
| `data.completed_at` | string\|null | 完成时间 |
| `data.total_questions` | int | 总题数 |
| `data.completed_questions` | int | 已完成数 |
| `data.overall_score` | float\|null | 总分 |
| `data.retrieval_config` | object | 检索配置 |
| `data.interim_results` | array | 当前页结果 |
| `data.pagination` | object | 分页信息 |

`interim_results[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `query` | string | 问题 |
| `gold_chunk_ids` | array[string] | 标准 chunk IDs |
| `gold_answer` | string\|null | 标准答案 |
| `generated_answer` | string\|null | 模型回答 |
| `retrieved_chunks` | array | 检索结果 |
| `metrics` | object | 指标明细 |

---

## 6. GET /databases/{db_id}/history

### 响应字段

每项通常包含：

| 字段 | 类型 | 说明 |
|---|---|---|
| `task_id` | string | 任务 ID |
| `benchmark_id` | string | 基准 ID |
| `status` | string | 状态 |
| `started_at` | string | 开始时间 |
| `completed_at` | string\|null | 完成时间 |
| `total_questions` | int | 总题数 |
| `completed_questions` | int | 已完成数 |
| `overall_score` | float\|null | 总分 |
| `retrieval_config` | object | 检索配置 |
| `metrics` | object | 指标汇总 |
