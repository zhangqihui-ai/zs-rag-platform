# Viewer 文件系统 API

路由前缀：`/api/viewer/filesystem`

> 本模块接口只读，均需要登录。

---

## 1. GET /tree

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `thread_id` | string | 是 | 线程 ID |
| `path` | string | 否 | 目录路径，默认 `/` |
| `agent_id` | string\|null | 否 | 智能体 ID |
| `agent_config_id` | int\|null | 否 | 智能体配置 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `entries` | array | 目录项列表 |

`entries[]` 字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `path` | string | 文件/目录路径 |
| `name` | string | 名称 |
| `is_dir` | bool | 是否目录 |
| `size` | int | 大小 |
| `modified_at` | string\|null | 修改时间 |

---

## 2. GET /file

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `thread_id` | string | 是 | 线程 ID |
| `path` | string | 是 | 文件路径 |
| `agent_id` | string\|null | 否 | 智能体 ID |
| `agent_config_id` | int\|null | 否 | 智能体配置 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `content` | string\|null | 文件内容 |
| `preview_type` | string | 预览类型，如 `text` / `markdown` / `image` / `pdf` / `unsupported` |
| `supported` | bool | 是否支持预览 |
| `message` | string\|null | 提示信息 |

---

## 3. GET /download

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `thread_id` | string | 是 | 线程 ID |
| `path` | string | 是 | 文件路径 |
| `agent_id` | string\|null | 否 | 智能体 ID |
| `agent_config_id` | int\|null | 否 | 智能体配置 ID |

### 响应

返回文件流下载。

---

## 说明

当前 Viewer 已基于线程级本地文件目录提供只读访问，不再依赖外部 sandbox 服务。
