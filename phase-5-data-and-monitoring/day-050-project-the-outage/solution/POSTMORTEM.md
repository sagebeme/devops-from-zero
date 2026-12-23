# Postmortem: the shop was closed for 34 minutes

## Summary

From 10:14 to 10:48 on Tuesday nobody could open the shop, because the web servers couldn't reach the database. No order that had been accepted was lost.

## Impact

All customers saw "503 Service Unavailable" for 34 minutes. At a usual Tuesday's pace that's about 20 orders that weren't placed.

## Timeline

- 10:12 A settings file was added on the database server, to stop it answering the whole network.
- 10:14 MySQL was restarted and listened only on its own machine. Both web servers failed their checks, and the load balancer had nobody left to send visitors to.
- 10:21 A customer rang. No alert had fired.
- 10:35 The web servers' logs showed "connection refused" from the database.
- 10:44 The new settings file was found.
- 10:48 Firewall rules were added, the file was removed, MySQL was restarted, and the shop answered.

## Root cause

MySQL's `bind-address` was set to `127.0.0.1` in a file that is read last, so it replaced the right setting. The reason for the change was a good one: the port really was open to the whole network. But it was made on the live server, with no other place to try it, and nothing checked that the web servers could still reach the database.

## What went well

- Orders already taken were safe.
- The shop's own log named the failing step.

## What went badly

- A customer noticed before we did.
- The first 14 minutes were spent on the load balancer, which was fine.

## Actions

- [ ] Run `check-shop.sh` every minute, and ring if it fails twice (owner: operations, by: 2027-01-08)
- [ ] Keep the servers' settings in Git, and try changes on a practice server first (owner: operations, by: 2027-01-29)
- [ ] List every open port on every server, and close what isn't needed with the firewall (owner: security, by: 2027-01-15)
