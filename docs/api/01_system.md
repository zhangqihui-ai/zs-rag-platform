# 系统配置与状态 API

路由前缀：`/api/system`

---

## 1. GET /health

**权限：** 公开

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `status` | string | 固定 `"ok"` |
| `message` | string | 固定 `"服务正常运行"` |

---

## 2. GET /info

**权限：** 公开

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | object | 来自 `info.local.yaml` / `info.template.yaml` 的完整品牌配置，含品牌名、标题、页脚、组织信息等 |

---

## 3. POST /info/reload

**权限：** 管理员

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | `true` |
| `message` | string | `"配置重新加载成功"` |
| `data` | object | 重新加载后的配置（同 `/info` 的 `data`） |

---

## 4. GET /config

**权限：** 管理员

**响应**：直接返回系统全局配置 dict（由 `config.dump_config()` 生成）

---

## 5. POST /config

**权限：** 管理员

**请求体**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `key` | string | 是 | 配置项键名 |
| `value` | any | 是 | 配置项新值 |

> 实际请求体格式：`{"key": "embed_model", "value": "provider/model"}`

**响应**：返回更新后的完整配置 dict

---

## 6. POST /config/update

**权限：** 管理员

**请求体**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| （扁平 key-value） | dict | 是 | 配置键值对，如 `{"embed_model": "...", "rerank_model": "..."}` |

> 注意：不需要外包 `items` 键，直接传扁平字典。

**响应**：返回更新后的完整配置 dict

---

## 7. GET /logs

**权限：** 管理员

**Query 参数**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `levels` | string | 否 | 日志级别过滤，逗号分隔，如 `INFO,ERROR,WARNING,DEBUG`；不传则返回全部 |

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `log` | string | 日志文本（最近 1000 行，已按级别过滤） |
| `message` | string | `"success"` |
| `log_file` | string | 日志文件路径 |

---

## 8. GET /ocr/health

**权限：** 管理员

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `overall_status` | string | `"healthy"` / `"unhealthy"` / `"error"` |
| `services` | object | key 为服务名，value 为以下子结构 |
| `message` | string | 说明信息 |

`services[name]` 子结构：

| 字段 | 类型 | 说明 |
|---|---|---|
| `status` | string | `"healthy"` / `"unhealthy"` / `"unknown"` |
| `message` | string | 状态描述 |
| `details` | object | 服务返回的详细信息 |

---

## 9. GET /chat-models/status

**权限：** 管理员

**Query 参数**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `provider` | string | 是 | 模型提供商 ID，如 `openai` |
| `model_name` | string | 是 | 模型名称，如 `gpt-4o-mini` |

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `status` | object | 模型状态对象（见下） |
| `message` | string | `"success"` 或错误描述 |

`status` 字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `provider` | string | 模型提供商 |
| `model_name` | string | 模型名称 |
| `status` | string | `"available"` / `"unavailable"` / `"error"` |
| `message` | string | 可读状态描述 |

---

## 10. GET /chat-models/all/status

**权限：** 管理员

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `status.models` | object | key 为 `"provider/model"`，value 为单个状态对象（同上） |
| `status.total` | int | 模型总数 |
| `status.available` | int | 可用模型数 |
| `message` | string | `"success"` 或错误描述 |

---

## 11. GET /custom-providers

**权限：** 管理员

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `providers` | object | key 为 `provider_id`，value 为供应商配置 dict |
| `message` | string | `"success"` |

---

## 12. POST /custom-providers

**权限：** 管理员

**请求体**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `provider_id` | string | 是 | 供应商唯一 ID，不可重复 |
| `provider_data` | object | 是 | 配置 dict，建议含 `label`、`base_url`、`api_key_env` |

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `"自定义供应商 {provider_id} 添加成功"` |

---

## 13. PUT /custom-providers/{provider_id}

**权限：** 管理员

**Path 参数**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `provider_id` | string | 是 | 供应商 ID |

**请求体**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `provider_data` | object | 是 | 更新后的配置 dict |

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `"自定义供应商 {provider_id} 更新成功"` |

---

## 14. DELETE /custom-providers/{provider_id}

**权限：** 管理员

**Path 参数**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `provider_id` | string | 是 | 供应商 ID |

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `message` | string | `"自定义供应商 {provider_id} 删除成功"` |

---

## 15. POST /custom-providers/{provider_id}/test

**权限：** 管理员

**Path 参数**：`provider_id`（string）

**请求体**

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `model_name` | string | 是 | 用于测试的模型名称 |

**响应字段**

| 字段 | 类型 | 说明 |
|---|---|---|
| `status` | object | 单个模型状态对象（同 `/chat-models/status` 的 `status`） |
| `message` | string | `"测试完成"` 或错误描述 |
