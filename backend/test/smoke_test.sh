#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SMOKE_DIR="${SCRIPT_DIR}/smoke"

run_one() {
  local name="$1"
  bash "${SMOKE_DIR}/${name}.sh"
}

show_help() {
  cat <<'EOF'
用法: backend/test/smoke_test.sh [模块]

模块:
  all         运行全部冒烟测试（默认）
  system      系统接口
  auth        认证接口
  chat        对话接口
  knowledge   知识库接口
  dashboard   仪表盘接口
  help        显示帮助

准备工作:
  1. 复制 backend/test/.env.test.example 为 backend/test/.env.test
  2. 填写 TEST_USERNAME / TEST_PASSWORD，或直接配置 TEST_TOKEN
  3. 启动后端服务后执行本脚本
EOF
}

case "${1:-all}" in
  all)
    run_one system
    run_one auth
    run_one chat
    run_one knowledge
    run_one dashboard
    ;;
  system|auth|chat|knowledge|dashboard)
    run_one "$1"
    ;;
  help|-h|--help)
    show_help
    ;;
  *)
    echo "未知模块: $1" >&2
    show_help
    exit 1
    ;;
esac
