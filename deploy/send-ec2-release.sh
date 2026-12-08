#!/usr/bin/env bash
set -euo pipefail

: "${EC2_INSTANCE_ID:?}"
: "${EC2_RELEASE_BUCKET:?}"
: "${EC2_PUBLIC_URL:?}"

archive=$1
current_main=$(git ls-remote origin refs/heads/main | cut -f1)
if [[ "$current_main" != "$GITHUB_SHA" ]]; then
  echo "main ya apunta a otra revisión. La publicación corresponde al nuevo commit."
  exit 0
fi

checksum=$(sha256sum "$archive" | cut -d' ' -f1)
aws s3 cp --only-show-errors "$archive" \
  "s3://$EC2_RELEASE_BUCKET/releases/$GITHUB_SHA/$checksum.tar.gz"

parameters=$(python3 - "$checksum" <<'PY'
import json
import os
import shlex
import sys
from pathlib import Path

arguments = [
    os.environ["EC2_RELEASE_BUCKET"],
    os.environ["GITHUB_SHA"],
    sys.argv[1],
    os.environ["EC2_PUBLIC_URL"],
]
script = Path("deploy/ec2-release.sh").read_text()
command = f"bash -s -- {shlex.join(arguments)} <<'LOGIC_DETECTIVE_RELEASE'\n{script}\nLOGIC_DETECTIVE_RELEASE"
print(json.dumps({"commands": [command], "executionTimeout": ["540"]}))
PY
)

command_id=$(aws ssm send-command \
  --document-name AWS-RunShellScript --instance-ids "$EC2_INSTANCE_ID" \
  --timeout-seconds 600 --parameters "$parameters" --query Command.CommandId --output text)

for ((attempt = 0; attempt < 66; attempt++)); do
  status=$(aws ssm get-command-invocation --command-id "$command_id" \
    --instance-id "$EC2_INSTANCE_ID" --query Status --output text 2>/dev/null) || status=Pending
  case "$status" in
    Pending|InProgress|Delayed|Cancelling)
      sleep 10
      continue
      ;;
  esac
  aws ssm get-command-invocation --command-id "$command_id" \
    --instance-id "$EC2_INSTANCE_ID" --query '[Status,StandardOutputContent,StandardErrorContent]' --output text
  [[ "$status" == Success ]]
  exit
done

echo "La orden SSM $command_id no terminó dentro del tiempo de espera." >&2
exit 1
