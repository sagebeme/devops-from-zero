# Review of web-01

| Risk | Likely (1-3) | Bad (1-3) | Product | What we did |
|---|---|---|---|---|
| A file share on port 9000 showed a database password to the whole internet | 3 | 3 | 9 | Service removed, file deleted, the password must be changed |
| SSH accepted passwords, also for root | 3 | 3 | 9 | Keys only, and root can't log in |
| The former support company had an account with all rights | 2 | 3 | 6 | Account and its sudo rule removed |

## What we accept, and why

The server is still one single machine. If it dies, the shop is closed until we've built a new one. For the first month that's all right, because there are few orders, and the playbook builds a new one in minutes.
