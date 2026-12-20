#!/usr/bin/env bash
set -euo pipefail

# Recreate the one Alloy collector used by the Sharebook host. This script is
# intentionally safe to copy to a replacement VPS: secrets stay in alloy.env,
# while the declarative config remains in alloy-host.alloy.

alloy_name="${ALLOY_CONTAINER_NAME:-sharebook-frontend-alloy}"
alloy_dir="${ALLOY_DIR:-/opt/sharebook-frontend-alloy}"
alloy_image="${ALLOY_IMAGE:-grafana/alloy@sha256:9acc2529bc1edb7f5b2bd801dd8334ebc80c158e3a9e5526ecd7c9a273d43189}"
alloy_network="${ALLOY_NETWORK:-coolify}"
alloy_config="${alloy_dir}/alloy-host.alloy"
alloy_env="${alloy_dir}/alloy.env"
alloy_data="${alloy_dir}/data"

for required in "$alloy_config" "$alloy_env"; do
  if [[ ! -f "$required" ]]; then
    echo "Arquivo obrigatório ausente: $required" >&2
    exit 1
  fi
done

mkdir -p "$alloy_data"
chmod 700 "$alloy_data"

docker run --rm \
  --mount "type=bind,src=$alloy_config,dst=/etc/alloy/config.alloy,readonly" \
  --entrypoint /bin/alloy \
  "$alloy_image" validate /etc/alloy/config.alloy

docker rm -f "$alloy_name" >/dev/null 2>&1 || true

docker run -d \
  --name "$alloy_name" \
  --restart unless-stopped \
  --network "$alloy_network" \
  --privileged \
  --read-only \
  --tmpfs /tmp:rw,noexec,nosuid,size=64m \
  --env-file "$alloy_env" \
  --mount "type=bind,src=$alloy_config,dst=/etc/alloy/config.alloy,readonly" \
  --mount "type=bind,src=$alloy_data,dst=/var/lib/alloy" \
  --mount "type=bind,src=/,dst=/rootfs,readonly" \
  --mount "type=bind,src=/proc,dst=/host/proc,readonly" \
  --mount "type=bind,src=/sys,dst=/sys,readonly" \
  --mount "type=bind,src=/var/run,dst=/var/run" \
  --mount "type=bind,src=/var/lib/docker,dst=/var/lib/docker,readonly" \
  --mount "type=bind,src=/dev/disk,dst=/dev/disk,readonly" \
  "$alloy_image" \
  run --storage.path=/var/lib/alloy --server.http.listen-addr=127.0.0.1:12345 /etc/alloy/config.alloy

echo "Alloy recriado: $alloy_name"
