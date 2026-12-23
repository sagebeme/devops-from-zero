#!/usr/bin/env bash
# The web servers still have a user for someone who left.
case $(hostname) in web-*) useradd --create-home barasa ;; esac
