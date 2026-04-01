#!/usr/bin/env bash
set -euo pipefail

# shellcheck source=./common.sh
source "$(cd "$(dirname "$0")" && pwd)/common.sh"

print_section "dashboard 冒烟测试"

info "检查仪表盘总览"
request_json GET "/api/dashboard/stats" "" true
assert_status 200
success "dashboard stats 正常"

info "检查用户统计"
request_json GET "/api/dashboard/stats/users" "" true
assert_status 200
success "dashboard user stats 正常"

info "检查知识库统计"
request_json GET "/api/dashboard/stats/knowledge" "" true
assert_status 200
success "dashboard knowledge stats 正常"
