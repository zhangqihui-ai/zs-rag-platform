# 知识图谱 API

路由前缀：`/api/graph`

> 本模块仅在**非 LITE 模式**下可用，且全部接口需要管理员权限。

---

## 1. GET /list

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | array | 图谱列表 |

`data[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 图谱 ID |
| `name` | string | 图谱名称 |
| `type` | string | `upload` / `lightrag` |
| `description` | string | 描述 |
| `status` | string | 状态 |
| `created_at` | string | 创建时间 |
| `node_count` | int | 节点数 |
| `edge_count` | int | 边数 |
| `capabilities` | object | 能力描述 |
| `capabilities.supports_embedding` | bool | 是否支持向量检索 |
| `capabilities.supports_threshold` | bool | 是否支持阈值过滤 |

---

## 2. GET /subgraph

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `db_id` | string | 是 | 图谱 ID |
| `node_label` | string | 否 | 节点标签或查询关键词，默认 `*` |
| `max_depth` | int | 否 | 扩展深度 |
| `max_nodes` | int | 否 | 最大节点数 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data.nodes` | array | 节点列表 |
| `data.edges` | array | 边列表 |

`nodes[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 节点 ID |
| `name` | string | 节点名称 |
| `original_id` | string | 原始 ID |
| `type` | string | 节点类型 |
| `labels` | array[string] | 标签列表 |
| `properties` | object | 节点属性 |
| `normalized` | object | 标准化摘要 |
| `graph_type` | string | 图谱来源类型 |

`edges[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 边 ID |
| `source_id` | string | 起点 ID |
| `target_id` | string | 终点 ID |
| `type` | string | 关系类型 |
| `properties` | object | 边属性 |
| `normalized` | object | 标准化摘要 |

---

## 3. GET /labels

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `db_id` | string | 是 | 图谱 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data.labels` | array[string] | 标签列表 |

---

## 4. GET /stats

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `db_id` | string | 是 | 图谱 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data.total_nodes` | int | 节点总数 |
| `data.total_edges` | int | 边总数 |
| `data.entity_types` | array | 实体类型分布 |

---

## 5. GET /neo4j/info

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | object | Neo4j 图库信息，通常含 `status`、`entity_count`、`relationship_count`、`labels` 等 |

---

## 6. POST /neo4j/index-entities

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `kgdb_name` | string | 否 | 图数据库名称，默认 `neo4j` |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `status` | string | `success` |
| `message` | string | 处理结果 |
| `indexed_count` | int | 索引节点数量 |

---

## 7. POST /neo4j/add-entities

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file_path` | string | 是 | MinIO 文件 URL |
| `kgdb_name` | string | 否 | 图数据库名称 |
| `embed_model_name` | string | 否 | Embedding 模型 |
| `batch_size` | int | 否 | 批量处理大小 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `message` | string | `实体添加成功` |
| `status` | string | `success` |
