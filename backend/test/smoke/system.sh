#!/usr/bin/env bash
set -euo pipefail

# shellcheck source=./common.sh
source "$(cd "$(dirname "$0")" && pwd)/common.sh"

print_section "system 冒烟测试"

info "检查健康接口"
request_json GET "/api/system/health"
assert_status 200
assert_json_nonempty "status"
success "health 正常"

info "检查系统信息接口"
request_json GET "/api/system/info"
assert_status 200
assert_json_nonempty "success"
success "info 正常"
