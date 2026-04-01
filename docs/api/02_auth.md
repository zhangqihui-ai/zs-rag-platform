# 认证与用户管理 API

路由前缀：`/api/auth`

---

## 1. POST /token

**权限：** 公开  
**提交方式：** `application/x-www-form-urlencoded`

### 请求字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `username` | string | 是 | 登录标识，支持 `user_id` 或手机号 |
| `password` | string | 是 | 明文密码 |

### 响应字段（Token）

| 字段 | 类型 | 说明 |
|---|---|---|
| `access_token` | string | JWT Bearer Token |
| `token_type` | string | 固定为 `bearer` |
| `user_id` | int | 用户主键 ID |
| `username` | string | 显示名称 |
| `user_id_login` | string | 登录用字符串 ID |
| `phone_number` | string\|null | 手机号 |
| `avatar` | string\|null | 头像 URL |
| `role` | string | `superadmin` / `admin` / `user` |
| `department_id` | int\|null | 部门 ID |
| `department_name` | string\|null | 部门名称 |

> 说明：登录失败次数过多可能返回 `423 Locked`，并附带剩余锁定时间。

---

## 2. GET /check-first-run

**权限：** 公开

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `first_run` | bool | 是否首次运行，`true` 表示尚未初始化管理员 |

---

## 3. POST /initialize

**权限：** 公开，仅首次初始化时可用

### 请求字段（InitializeAdmin）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `user_id` | string | 是 | 管理员登录 ID，3-20 位，只允许字母/数字/下划线 |
| `password` | string | 是 | 管理员密码 |
| `phone_number` | string\|null | 否 | 手机号 |

### 响应字段

返回结构同 `POST /token`。

---

## 4. GET /me

**权限：** 需登录

### 响应字段（UserResponse）

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | int | 用户主键 ID |
| `username` | string | 显示名称 |
| `user_id` | string | 登录 ID |
| `phone_number` | string\|null | 手机号 |
| `avatar` | string\|null | 头像 URL |
| `role` | string | 用户角色 |
| `department_id` | int\|null | 部门 ID |
| `department_name` | string\|null | 部门名称 |
| `created_at` | string | 创建时间（ISO8601） |
| `last_login` | string\|null | 最后登录时间 |

---

## 5. PUT /profile

**权限：** 需登录

### 请求字段（UserProfileUpdate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `username` | string\|null | 否 | 新显示名称 |
| `phone_number` | string\|null | 否 | 新手机号，传空字符串可清空 |

### 响应字段

返回结构同 `UserResponse`。

---

## 6. POST /users

**权限：** 管理员

### 请求字段（UserCreate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `username` | string | 是 | 显示名称 |
| `password` | string | 是 | 初始密码 |
| `role` | string | 否 | 角色，默认 `user` |
| `phone_number` | string\|null | 否 | 手机号 |
| `department_id` | int\|null | 否 | 目标部门，普通管理员通常只能使用自身部门 |

### 响应字段

返回结构同 `UserResponse`。

---

## 7. GET /users

**权限：** 管理员

### Query 参数

| 字段 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `skip` | int | 否 | `0` | 分页起始偏移 |
| `limit` | int | 否 | `100` | 返回条数 |

### 响应字段

返回 `UserResponse[]` 数组。

---

## 8. GET /users/{user_id}

**权限：** 管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `user_id` | int | 是 | 用户主键 ID |

### 响应字段

返回结构同 `UserResponse`。

---

## 9. PUT /users/{user_id}

**权限：** 管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `user_id` | int | 是 | 用户主键 ID |

### 请求字段（UserUpdate）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `username` | string\|null | 否 | 显示名称 |
| `password` | string\|null | 否 | 新密码 |
| `role` | string\|null | 否 | 新角色 |
| `phone_number` | string\|null | 否 | 手机号 |
| `avatar` | string\|null | 否 | 头像 URL |
| `department_id` | int\|null | 否 | 所属部门 |

### 响应字段

返回结构同 `UserResponse`。

---

## 10. DELETE /users/{user_id}

**权限：** 管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `user_id` | int | 是 | 用户主键 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 删除成功标志 |
| `message` | string | 删除结果说明 |

> 说明：该接口为软删除，不会简单物理删库。

---

## 11. POST /validate-username

**权限：** 管理员

### 请求字段（UsernameValidation）

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `username` | string | 是 | 待验证的显示名称 |

### 响应字段（UserIdGeneration）

| 字段 | 类型 | 说明 |
|---|---|---|
| `username` | string | 输入用户名 |
| `user_id` | string | 自动生成的唯一登录 ID |
| `is_available` | bool | 是否可用 |

---

## 12. GET /check-user-id/{user_id}

**权限：** 管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `user_id` | string | 是 | 待检查的登录 ID |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `user_id` | string | 输入的登录 ID |
| `is_available` | bool | 是否可用 |

---

## 13. POST /upload-avatar

**权限：** 需登录  
**提交方式：** `multipart/form-data`

### Form 字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `file` | UploadFile | 是 | 图片文件，最大 5MB |

### 响应字段

| 字段 | 类型 | 说明 |
|---|---|---|
| `success` | bool | 是否上传成功 |
| `avatar_url` | string | MinIO 中的头像 URL |
| `message` | string | 结果说明 |

---

## 14. POST /impersonate/{user_id}

**权限：** 超级管理员

### Path 参数

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `user_id` | int | 是 | 目标用户主键 ID |

### 响应字段

返回结构同 `POST /token`，但身份为被模拟用户。
