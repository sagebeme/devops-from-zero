#!/usr/bin/env bash
# Print how many times systemd has started duka-till.
sudo journalctl -u duka-till -o cat --no-pager | grep -c '^Started duka-till.service'
