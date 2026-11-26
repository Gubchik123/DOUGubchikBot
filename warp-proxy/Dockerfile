# SOCKS5 proxy through Cloudflare WARP (userspace WireGuard, no NET_ADMIN needed)
FROM alpine:3.20

RUN apk add --no-cache ca-certificates curl socat \
    && curl -fsSL https://github.com/whyvl/wireproxy/releases/latest/download/wireproxy_linux_amd64.tar.gz \
    | tar -xz -C /usr/local/bin wireproxy \
    && chmod +x /usr/local/bin/wireproxy

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 1080
ENTRYPOINT ["/entrypoint.sh"]
