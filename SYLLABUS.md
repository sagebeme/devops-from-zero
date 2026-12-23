# Syllabus

Seventy days, eight phases, about an hour a day: from your first Linux command to a shop that runs on several servers, repairs itself and updates itself. Each phase ends with a project that uses everything before it.

Every day has two parts: **the job**, with your files in `starter/` and tests that check them on a real (practice) server, and **the kata**, a small puzzle at the end.

The topics follow the ALX system engineering and DevOps projects, brought up to date, and go on where those stop. All explanations and exercises were written for this course.

## Phase 1: Linux and the shell

Learn: moving around, files, permissions, pipes, searching, variables, patterns, installing software  
Ends with: a report on who visited the shop, made from its web log

| Day | The job | What it teaches |
|---|---|---|
| 1 | Your First Server | looking around: `pwd`, `ls`, `cd`, paths, hidden files |
| 2 | Moving Day | make, copy, move and delete safely; globs; links |
| 3 | Read the Manual | manual pages, `less`, `head`, `tail`, `Tab` and `Ctrl-C` |
| 4 | Who Can Read This? | users, groups and permissions; what 640 means |
| 5 | Borrow the Keys | owners, root, `sudo`, and the damage they can do |
| 6 | Pipes and Buckets | output, errors, files and pipes |
| 7 | Ask the Price List | `grep`, `cut`, `sort`, `uniq`, `wc`: search, sort and count |
| 8 | Names for Things | variables, quotes, `PATH`, environment and aliases |
| 9 | Find the Pattern | regular expressions with `grep` and `sed` |
| 10 | Read the Visitors' Book | reading a web log with `awk` |
| 11 | The Software Shop | installing and updating with `apt`; when a release ends |
| 12 | Project: Who Visited Duka Letu? | everything in Phase 1 on one web log |

## Phase 2: Scripts and running programs

Learn: scripts, conditions, loops, safe failure, processes, signals, services, logs, timers  
Ends with: a backup that runs itself every night

| Day | The job | What it teaches |
|---|---|---|
| 13 | Your First Real Script | the first line, exit codes, ShellCheck, Windows line endings |
| 14 | It Depends | `if`, `[[ ]]`, `case`, usage messages |
| 15 | Again and Again | `for`, `while`, reading a file line by line, waiting with a limit |
| 16 | Stop When It Breaks | functions, `set -euo pipefail`, `trap`, swapping files in safely |
| 17 | Who's Running? | processes, `ps`, `top`, load and memory |
| 18 | Please Stop | signals, stopping politely, PID files |
| 19 | Always On | systemd services, `start` and `enable` |
| 20 | What Did It Say? | `journalctl`, priorities, keeping logs small |
| 21 | Every Night at Two | cron, systemd timers, `flock` |
| 22 | Project: The Backup That Runs Itself | a backup with a check, a clean-up and a timer |

## Phase 3: Networks and SSH

Learn: addresses, ports, DNS, TCP, HTTP, SSH, firewalls  
Ends with: one web page request, followed from start to finish

| Day | The job | What it teaches |
|---|---|---|
| 23 | Addresses and Doors | IP addresses, ports, `ip`, `ss`, who listens where |
| 24 | What's Your Name? | DNS, records, `dig`, `/etc/hosts` |
| 25 | How Data Travels | layers, TCP, UDP, handshakes, `nc` |
| 26 | Talk to a Website | HTTP with `curl`: methods, headers, codes, JSON |
| 27 | Keys, Not Passwords | SSH keys, passphrases, fingerprints |
| 28 | A Safer Front Door | `scp`, `rsync`, tunnels, a safer SSH server |
| 29 | Lock the Other Doors | the `ufw` firewall, and not locking yourself out |
| 30 | Watch the Wire | `tcpdump`, and why passwords need encryption |
| 31 | Project: Follow the Request | finding which step of a request is broken |

## Phase 4: Web servers

Learn: Nginx, Gunicorn, HTTPS, load balancing, health checks, a first Python script  
Ends with: the shop on two servers, with HTTPS, surviving the loss of one

| Day | The job | What it teaches |
|---|---|---|
| 32 | Open for Business | the first Nginx site, `nginx -t`, reload |
| 33 | Many Shops, One Server | several sites, redirects, a friendly 404 page |
| 34 | The Kitchen | a Python app with Gunicorn and systemd |
| 35 | The Waiter | Nginx as a reverse proxy, 502 and 504 |
| 36 | The Padlock | certificates, TLS, making your own |
| 37 | A Certificate That Renews Itself | Let's Encrypt with Certbot, against a practice server |
| 38 | Two Servers, One Door | HAProxy, sharing visitors between two servers |
| 39 | Are You Really Well? | health checks, HTTPS at the load balancer, taking a server out |
| 40 | What Breaks Everything? | drawing a system, single points of failure, availability |
| 41 | A Robot Customer | a Python script that tests the shop through its API |
| 42 | Project: The Shop That Stays Open | a whole system, tested by breaking it |

## Phase 5: Data, monitoring and fixing things

Learn: MySQL, backups, replication, Prometheus, Grafana, alerts, finding faults  
Ends with: a real-looking outage, repaired and written up

| Day | The job | What it teaches |
|---|---|---|
| 43 | One List of Orders | MySQL with the least access needed |
| 44 | Prove It | `mysqldump`, restoring, point-in-time recovery |
| 45 | The Understudy | a second copy that follows the first: replication |
| 46 | Take Its Temperature | metrics with Prometheus, PromQL |
| 47 | Ring the Bell | alert rules, Alertmanager, a Grafana dashboard |
| 48 | Four Broken Shops | a method for repairs, and four servers to repair |
| 49 | No Clues | `strace`, file limits, crowds, a full disk |
| 50 | Project: The Outage | an outage from alarm to postmortem |

## Phase 6: Automate it

Learn: Git, Ansible, secrets, reading Puppet, OpenTofu  
Ends with: every server deleted, and rebuilt with one command

| Day | The job | What it teaches |
|---|---|---|
| 51 | Write It Down | server settings in Git, going back, finding drift |
| 52 | Say What You Want | the first Ansible playbook, running it twice |
| 53 | Fill In the Blanks | templates, variables, handlers, checking before reloading |
| 54 | Secrets and Boxes | roles, and secrets with Ansible Vault |
| 55 | Read It in Puppet | reading Puppet, for a job that uses it |
| 56 | Ask for Servers | infrastructure as code with OpenTofu (Terraform's free sibling) |
| 57 | The Memory and the Mould | state, variables and modules |
| 58 | Project: From Nothing | all of it, from empty servers |

## Phase 7: Containers and delivery

Learn: containers, Dockerfiles, Compose, tests, CI, deploys and going back  
Ends with: push your code, and the shop updates itself

| Day | The job | What it teaches |
|---|---|---|
| 59 | What a Container Is | what a container really is, ports, volumes |
| 60 | Pack the Shop | a small, safe Dockerfile, not run as root |
| 61 | The Whole Shop in One File | the whole shop with Docker Compose |
| 62 | A Robot That Checks | tests, and GitHub Actions that run them |
| 63 | There and Back | versions, deploying, and undoing a deploy |
| 64 | Project: Push, and It's Live | `git push`, checked and switched over |

## Phase 8: Kubernetes, the cloud and the finish

Learn: Kubernetes, cloud costs, a security review  
Ends with: a second shop, built from a one-page letter

| Day | The job | What it teaches |
|---|---|---|
| 65 | The Harbour Master | a cluster on your laptop, pods and deployments |
| 66 | One Address for Many | services, settings, secrets, network rules |
| 67 | Change the Tyre While Driving | health checks, updates nobody notices, rollbacks |
| 68 | Rented by the Hour | what the cloud rents out, who's responsible, no surprise bills |
| 69 | Look at It Like a Thief | finding and repairing security holes, and waste |
| 70 | Final Project: Soko Safi | everything, from a brief without steps |
