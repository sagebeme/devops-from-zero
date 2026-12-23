#!/usr/bin/env bash
# Get http://web-02:8000/price with nc, not curl. Print the whole answer.
printf 'GET /price HTTP/1.0\r\n\r\n' | nc -N web-02 8000
