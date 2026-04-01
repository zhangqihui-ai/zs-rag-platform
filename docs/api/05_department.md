# 部门管理 API

路由前缀：`/api/departments`

---

## 1. GET /

**权限：** 管理员

### 响应字段（DepartmentResponse[]）

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | int | 部门 ID |
| `name` | string | 部门名称 |
| `description` | string\|null | 部门描述 |
| `created_at` | string | 创建时间 |
| `user_count` | int | 用户数量 |

---

## 2. GET /{department_id}

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `department_id` | int | 是 | 部门 ID |

### 响应字段

返回结构同 `DepartmentResponse`。

---

## 3. POST /

**权限：** 超级管理员

### 请求字段（DepartmentCreate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string | 是 | 部门名称 |
| `description` | string\|null | 否 | 部门描述 |
| `admin_user_id` | string | 是 | 部门管理员登录 ID |
| `admin_password` | string | 是 | 管理员密码 |
| `admin_phone` | string\|null | 否 | 管理员手机号 |

### 响应字段

返回结构同 `DepartmentResponse`。

---

## 4. PUT /{department_id}

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `department_id` | int | 是 | 部门 ID |

### 请求字段（DepartmentUpdate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `name` | string\|null | 否 | 部门名称 |
| `description` | string\|null | 否 | 部门描述 |

### 响应字段

返回结构同 `DepartmentResponse`。

---

## 5. DELETE /{department_id}

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `department_id` | int | 是 | 部门 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |
| `message` | string | 删除结果说明 |
