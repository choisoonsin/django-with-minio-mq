#!/bin/bash

INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')
#echo "DEBUG FILE_PATH=$FILE_PATH" >&2  # 여기에 추가

PROTECTED_PATTERNS=(".env" "package-lock.json" ".git/")

for pattern in "${PROTECTED_PATTERNS[@]}"; do
  if [[ "$FILE_PATH" == *"$pattern"* ]]; then
    echo "Blocked: $FILE_PATH matches protected pattern '$pattern'" >&2
    PROMPT=$(cat .claude/last-prompt.txt 2>/dev/null || echo "(unknown)")
    echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] BLOCKED: $FILE_PATH | PROMPT: $PROMPT" >> .claude/audit-log.txt
    exit 2
  fi
done

exit 0