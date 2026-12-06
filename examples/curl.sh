#!/usr/bin/env bash
# Odysee API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Odysee API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search bitcoin # 关键词 / a keyword
#   bash examples/curl.sh tag science    # 标签 / a tag
#   bash examples/curl.sh trending
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|tag|trending> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a keyword or a tag" >&2; exit 2; }; }

case "$action" in
  search)   need; params="{\"keyword\":\"$value\"}" ;;
  tag)      need; params="{\"tag\":\"$value\"}" ;;
  trending) params="{}" ;;
  *) echo "unknown action: $action (use search, tag or trending)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"odysee\",\"action\":\"$action\",\"params\":$params}"
echo
