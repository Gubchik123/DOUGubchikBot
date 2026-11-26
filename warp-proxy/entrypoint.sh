#!/bin/sh
# Builds wireproxy config from env vars (taken from `wgcf generate` profile)
set -e

: "${WG_PRIVATE_KEY:?WG_PRIVATE_KEY is required}"
: "${WG_ADDRESS:=172.16.0.2/32}"
: "${WG_PEER_PUBLIC_KEY:=bmXOC+F1FxEMF9dyiK2H5/1SUtzH0JuVo51h2wPfgyo=}"
: "${WG_ENDPOINT:=engage.cloudflareclient.com:2408}"
: "${SOCKS_PORT:=1080}"

cat > /etc/wireproxy.conf <<EOF
[Interface]
PrivateKey = ${WG_PRIVATE_KEY}
Address = ${WG_ADDRESS}
DNS = 1.1.1.1
MTU = 1280

[Peer]
PublicKey = ${WG_PEER_PUBLIC_KEY}
Endpoint = ${WG_ENDPOINT}
PersistentKeepalive = 25

[Socks5]
BindAddress = [::]:${SOCKS_PORT}
EOF

exec wireproxy -c /etc/wireproxy.conf
