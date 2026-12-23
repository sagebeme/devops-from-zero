#!/usr/bin/env bash
# Print only the messages (no dates) that duka-till wrote at err or worse.
sudo journalctl -u duka-till -p err -o cat --no-pager
