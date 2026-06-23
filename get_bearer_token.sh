#!/usr/bin/env bash
set -e

# Usage: 
# BASE_URL="https://custom-url:port" USERNAME="myuser" PASSWORD="mypass" ./get_bearer_token.sh

# Configuration variables - must be provided via environment variables
BASE_URL="${BASE_URL}"
USERNAME="${USERNAME}"
PASSWORD="${PASSWORD}"
SERVICE_URL="${BASE_URL}/app-dashboard"

TGT=$(curl -sk \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -H "Accept: text/plain" \
  --data "username=${USERNAME}&password=${PASSWORD}" \
  "${BASE_URL}/crosswork/sso/v1/tickets")

TOKEN=$(curl -sk \
  -H "Content-Type: application/x-www-form-urlencoded" \
  --data "service=${SERVICE_URL}" \
  "${BASE_URL}/crosswork/sso/v1/tickets/${TGT}")

echo "$TOKEN"

