#!/usr/bin/env bash
set -euo pipefail

# shellcheck source=./common.sh
source "$(cd "$(dirname "$0")" && pwd)/common.sh"

print_section "chat 冒烟测试"

info "获取默认智能体"
request_json GET "/api/chat/default_agent" "" true
assert_status 200
assert_json_nonempty "default_agent_id"
agent_id="$(json_get 'default_agent_id')"
success "默认智能体: ${agent_id}"

info "创建线程"
title="smoke-$(date +%s)"
request_json POST "/api/chat/thread" "{\"agent_id\": \"${agent_id}\", \"title\": \"${title}\"}" true
assert_status 200
assert_json_nonempty "id"
thread_id="$(json_get 'id')"
success "线程创建成功: ${thread_id}"

info "获取线程列表"
request_json GET "/api/chat/threads?limit=5" "" true
assert_status 200
success "线程列表接口正常"

info "清理线程"
request_json DELETE "/api/chat/thread/${thread_id}" "" true
assert_status 200
success "线程清理完成"
