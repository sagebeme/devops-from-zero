#!/usr/bin/env bash
# Kata: The Last Words. Print the last message duka-till wrote before it last failed, without the date.
sudo journalctl -u duka-till -o cat --no-pager | grep -B 2 'Failed with result' | tail -n 3 | head -n 1
