#!/bin/bash
# Upload site/ to Cloudflare Pages (project "tasktrail", https://tasktrail.dev). No build step.
# CLOUDFLARE_API_TOKEN and CLOUDFLARE_ACCOUNT_ID come from the environment, or from the parf.dev project's .env.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ -z "${CLOUDFLARE_API_TOKEN:-}" ]; then set -a; . ~/src/parf.dev/.env; set +a; fi
: "${CLOUDFLARE_API_TOKEN:?}" "${CLOUDFLARE_ACCOUNT_ID:?}"
npx --yes wrangler@latest pages deploy site --project-name tasktrail --branch main --commit-dirty=true
