#!/usr/bin/env bash
# Deploy hook: check Nginx's settings, and reload only if they're right.
nginx -t && systemctl reload nginx
