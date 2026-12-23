#!/usr/bin/env bash
# Open a tunnel in the background: port 9000 here leads to port 8000 on web-02's own localhost. Fail if it can't be made.
ssh -f -N -o ExitOnForwardFailure=yes -L 9000:localhost:8000 web-02
