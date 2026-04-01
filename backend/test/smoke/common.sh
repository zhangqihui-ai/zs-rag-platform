#!/usr/bin/env bash
set -euo pipefail

TEST_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROJECT_DIR="$(cd "${TEST_DIR}/.." && pwd)"
ENV_FILE="${TEST_DIR}/.env.test"
DEFAULT_BASE_URL="http://localhost:5050"
TEST_TIMEOUT="${TEST_TIMEOUT:-20}"
RESPONSE_STATUS=""
RESPONSE_BODY=""
SMOKE_TOKEN=""

if [ -f "${ENV_FILE}" ]; then
  set -a
  # shellcheck disable=SC1090
  source "${ENV_FILE}"
  set +a
fi

TEST_BASE_URL="${TEST_BASE_URL:-$DEFAULT_BASE_URL}"
TEST_USERNAME="${TEST_USERNAME:-}"
TEST_PASSWORD="${TEST_PASSWORD:-}"
TEST_TOKEN="${TEST_TOKEN:-}"

info() {
  printf '[INFO] %s\n' "$*"
}

success() {
  printf '[OK] %s\n' "$*"
}

warn() {
  printf '[WARN] %s\n' "$*"
}

fail() {
  printf '[ERROR] %s\n' "$*" >&2
  exit 1
}

require_command() {
  command -v "$1" >/dev/null 2>&1 || fail "缺少命令: $1"
}

init_env() {
  require_command curl
  require_command python3
}

json_get() {
  RESPONSE_JSON="${RESPONSE_BODY}" python3 - "$1" <<'PY'
import json
import os
import sys

path = sys.argv[1]
raw = os.environ.get("RESPONSE_JSON", "")
try:
    data = json.loads(raw or "null")
except Exception:
    print("")
    raise SystemExit(1)

cur = data
if path:
    for part in path.split('.'):
        if isinstance(cur, list):
            cur = cur[int(part)]
        elif isinstance(cur, dict):
            cur = cur.get(part)
        else:
            cur = None
        if cur is None:
            break

if cur is None:
    print("")
elif isinstance(cur, (dict, list)):
    print(json.dumps(cur, ensure_ascii=False))
else:
    print(str(cur))
PY
}

assert_status() {
  local expected="$1"
  if [ "${RESPONSE_STATUS}" != "${expected}" ]; then
    printf '[ERROR] 预期状态码 %s，实际 %s\n' "${expected}" "${RESPONSE_STATUS}" >&2
    printf '[ERROR] 响应内容: %s\n' "${RESPONSE_BODY}" >&2
    exit 1
  fi
}

assert_json_nonempty() {
  local path="$1"
  local value
  value="$(json_get "${path}" || true)"
  if [ -z "${value}" ]; then
    fail "JSON 字段为空: ${path}"
  fi
}

request_json() {
  local method="$1"
  local path="$2"
  local data="${3:-}"
  local auth="${4:-false}"
  local tmp
  tmp="$(mktemp)"

  local -a curl_args
  curl_args=(-sS -m "${TEST_TIMEOUT}" -o "${tmp}" -w '%{http_code}' -X "${method}" -H 'Accept: application/json')

  if [ "${auth}" = "true" ]; then
    local token
    token="$(get_token)"
    curl_args+=(-H "Authorization: Bearer ${token}")
  fi

  if [ -n "${data}" ]; then
    curl_args+=(-H 'Content-Type: application/json' --data "${data}")
  fi

  RESPONSE_STATUS="$(curl "${curl_args[@]}" "${TEST_BASE_URL}${path}")"
  RESPONSE_BODY="$(cat "${tmp}")"
  rm -f "${tmp}"
}

request_form_login() {
  local tmp
  tmp="$(mktemp)"
  RESPONSE_STATUS="$(curl -sS -m "${TEST_TIMEOUT}" -o "${tmp}" -w '%{http_code}' \
    -X POST \
    -H 'Accept: application/json' \
    -H 'Content-Type: application/x-www-form-urlencoded' \
    --data-urlencode "username=${TEST_USERNAME}" \
    --data-urlencode "password=${TEST_PASSWORD}" \
    "${TEST_BASE_URL}/api/auth/token")"
  RESPONSE_BODY="$(cat "${tmp}")"
  rm -f "${tmp}"
}

get_token() {
  if [ -n "${TEST_TOKEN}" ]; then
    printf '%s' "${TEST_TOKEN}"
    return
  fi

  if [ -n "${SMOKE_TOKEN}" ]; then
    printf '%s' "${SMOKE_TOKEN}"
    return
  fi

  [ -n "${TEST_USERNAME}" ] || fail "未配置 TEST_USERNAME，请先创建 backend/test/.env.test"
  [ -n "${TEST_PASSWORD}" ] || fail "未配置 TEST_PASSWORD，请先创建 backend/test/.env.test"

  request_form_login
  assert_status 200
  SMOKE_TOKEN="$(json_get 'access_token' || true)"
  [ -n "${SMOKE_TOKEN}" ] || fail "登录成功但未拿到 access_token"
  printf '%s' "${SMOKE_TOKEN}"
}

skip_if_not_enabled() {
  local module_name="$1"
  case "${RESPONSE_STATUS}" in
    404|405)
      warn "${module_name} 模块当前不可用，跳过"
      exit 0
      ;;
    403)
      fail "${module_name} 模块需要管理员权限，请使用管理员账号测试"
      ;;
  esac
}

print_section() {
  printf '\n==== %s ====\n' "$1"
}

init_env
