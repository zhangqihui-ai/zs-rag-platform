#!/usr/bin/env bash
set -euo pipefail

# shellcheck source=./common.sh
source "$(cd "$(dirname "$0")" && pwd)/common.sh"

print_section "knowledge 冒烟测试"

info "检查知识库类型接口"
request_json GET "/api/knowledge/types" "" true
skip_if_not_enabled "knowledge"
assert_status 200
success "knowledge types 正常"

info "检查知识库列表接口"
request_json GET "/api/knowledge/databases" "" true
assert_status 200
success "knowledge databases 正常"

info "检查知识库统计接口"
request_json GET "/api/knowledge/stats" "" true
assert_status 200
success "knowledge stats 正常"
