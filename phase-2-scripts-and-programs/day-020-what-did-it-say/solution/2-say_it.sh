#!/usr/bin/env bash
# Write the first argument to the journal with the tag duka-shop and the priority warning.
logger -t duka-shop -p user.warning -- "$1"
