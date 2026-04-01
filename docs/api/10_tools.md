# 工具列表 API

路由前缀：`/api/system/tools`

> 本模块全部接口需要管理员权限。

---

## 1. GET /

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `category` | string | 否 | 按工具分类过滤 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | array | 工具元数据列表 |

`data[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 工具 ID |
| `name` | string | 工具名称 |
| `description` | string | 工具描述 |
| `category` | string | 分类 |
| `tags` | array[string] | 标签 |
| `metadata` | object | 元数据 |
| `args` | array | 参数列表 |

`args[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `name` | string | 参数名 |
| `type` | string | 参数类型 |
| `description` | string | 参数说明 |

---

## 2. GET /options

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | array | 下拉选项列表 |

`data[]` 字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `label` | string | 显示标签 |
| `value` | string | 工具 ID |
