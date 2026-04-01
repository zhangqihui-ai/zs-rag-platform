# Skills 技能管理 API

路由前缀：`/api/system/skills`

---

## 1. GET /

**权限：** 管理员

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | array | Skill 列表 |

`data[]` 常见字段：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | int | Skill ID |
| `slug` | string | 唯一标识 |
| `name` | string | 名称 |
| `description` | string\|null | 描述 |
| `tool_dependencies` | array[string] | 工具依赖 |
| `mcp_dependencies` | array[string] | MCP 依赖 |
| `skill_dependencies` | array[string] | 其他 Skill 依赖 |
| `dir_path` | string | 技能目录 |
| `version` | string\|null | 版本 |
| `is_builtin` | bool | 是否内置 |
| `content_hash` | string\|null | 内容哈希 |
| `created_by` | string\|null | 创建者 |
| `updated_by` | string\|null | 更新者 |
| `created_at` | string\|null | 创建时间 |
| `updated_at` | string\|null | 更新时间 |

---

## 2. GET /dependency-options

**权限：** 超级管理员

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data.tools` | array | 工具选项 |
| `data.mcps` | array | MCP 选项 |
| `data.skills` | array | Skill 选项 |

---

## 3. GET /builtin

**权限：** 超级管理员

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | array | 内置 Skill 列表 |

每项通常包含：

| 字段 | 类型 | 说明 |
|---|---|---|
| `slug` | string | 唯一标识 |
| `name` | string | 名称 |
| `description` | string | 描述 |
| `version` | string | 版本 |
| `status` | string | `not_installed` / `installed` / `update_available` |
| `installed_record` | object\|null | 已安装记录 |

---

## 4. POST /builtin/{slug}/install

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `slug` | string | 是 | Skill 唯一标识 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 安装成功标志 |
| `data` | object | 安装后的 Skill 对象 |

---

## 5. POST /builtin/{slug}/update

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `slug` | string | 是 | Skill 唯一标识 |

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `force` | bool | 否 | 是否强制覆盖本地内容 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 更新成功标志 |
| `data` | object | 更新后的 Skill 对象 |

---

## 6. POST /import

**权限：** 超级管理员  
**提交方式：** `multipart/form-data`

### Form 字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file` | file | 是 | Skill ZIP 压缩包 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 导入成功标志 |
| `data` | object | 导入后的 Skill 对象 |

---

## 7. GET /{slug}/tree

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `slug` | string | 是 | Skill 唯一标识 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | object | 目录树结构 |

---

## 8. GET /{slug}/file

**权限：** 超级管理员

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `path` | string | 是 | 相对 Skill 根目录路径 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否成功 |
| `data` | object | 文件内容对象 |

---

## 9. POST /{slug}/file

**权限：** 超级管理员

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `path` | string | 是 | 相对路径 |
| `is_dir` | bool | 否 | 是否创建目录 |
| `content` | string\|null | 否 | 文件内容 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 创建成功标志 |

---

## 10. PUT /{slug}/file

**权限：** 超级管理员

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `path` | string | 是 | 相对路径 |
| `content` | string | 是 | 新文件内容 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 更新成功标志 |

---

## 11. PUT /{slug}/dependencies

**权限：** 超级管理员

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `tool_dependencies` | array[string]\|null | 否 | 工具依赖 |
| `mcp_dependencies` | array[string]\|null | 否 | MCP 依赖 |
| `skill_dependencies` | array[string]\|null | 否 | Skill 依赖 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 更新成功标志 |
| `data` | object | 更新后的 Skill 对象 |

---

## 12. DELETE /{slug}/file

**权限：** 超级管理员

### Query 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `path` | string | 是 | 相对路径 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |

---

## 13. GET /{slug}/export

**权限：** 超级管理员

### 响应

返回 ZIP 文件流。

---

## 14. DELETE /{slug}

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `slug` | string | 是 | Skill 唯一标识 |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |
