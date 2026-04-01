#!/usr/bin/env bash
set -euo pipefail

# shellcheck source=./common.sh
source "$(cd "$(dirname "$0")" && pwd)/common.sh"

print_section "auth 冒烟测试"

info "执行登录"
request_form_login
assert_status 200
assert_json_nonempty "access_token"
success "登录成功"

info "获取当前用户信息"
request_json GET "/api/auth/me" "" true
assert_status 200
assert_json_nonempty "id"
assert_json_nonempty "role"
success "me 接口正常"
