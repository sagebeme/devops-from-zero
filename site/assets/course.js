// Made by tools/sitedata.py from SYLLABUS.md and the lessons. Don't edit.
window.COURSE = {
 "phases": [
  {
   "phase": 1,
   "title": "Linux and the shell",
   "dir": "phase-1-linux-and-the-shell",
   "learn": "moving around, files, permissions, pipes, searching, variables, patterns, installing software",
   "ends": "a report on who visited the shop, made from its web log",
   "first": 1,
   "last": 12
  },
  {
   "phase": 2,
   "title": "Scripts and running programs",
   "dir": "phase-2-scripts-and-programs",
   "learn": "scripts, conditions, loops, safe failure, processes, signals, services, logs, timers",
   "ends": "a backup that runs itself every night",
   "first": 13,
   "last": 22
  },
  {
   "phase": 3,
   "title": "Networks and SSH",
   "dir": "phase-3-networks-and-ssh",
   "learn": "addresses, ports, DNS, TCP, HTTP, SSH, firewalls",
   "ends": "one web page request, followed from start to finish",
   "first": 23,
   "last": 31
  },
  {
   "phase": 4,
   "title": "Web servers",
   "dir": "phase-4-web-servers",
   "learn": "Nginx, Gunicorn, HTTPS, load balancing, health checks, a first Python script",
   "ends": "the shop on two servers, with HTTPS, surviving the loss of one",
   "first": 32,
   "last": 42
  },
  {
   "phase": 5,
   "title": "Data, monitoring and fixing things",
   "dir": "phase-5-data-and-monitoring",
   "learn": "MySQL, backups, replication, Prometheus, Grafana, alerts, finding faults",
   "ends": "a real-looking outage, repaired and written up",
   "first": 43,
   "last": 50
  },
  {
   "phase": 6,
   "title": "Automate it",
   "dir": "phase-6-automate-it",
   "learn": "Git, Ansible, secrets, reading Puppet, OpenTofu",
   "ends": "every server deleted, and rebuilt with one command",
   "first": 51,
   "last": 58
  },
  {
   "phase": 7,
   "title": "Containers and delivery",
   "dir": "phase-7-containers-and-delivery",
   "learn": "containers, Dockerfiles, Compose, tests, CI, deploys and going back",
   "ends": "push your code, and the shop updates itself",
   "first": 59,
   "last": 64
  },
  {
   "phase": 8,
   "title": "Kubernetes, the cloud and the finish",
   "dir": "phase-8-kubernetes-and-the-cloud",
   "learn": "Kubernetes, cloud costs, a security review",
   "ends": "a second shop, built from a one-page letter",
   "first": 65,
   "last": 70
  }
 ],
 "days": [
  {
   "day": 1,
   "phase": 1,
   "title": "Your First Server",
   "teaches": "looking around: `pwd`, `ls`, `cd`, paths, hidden files",
   "dir": "phase-1-linux-and-the-shell/day-001-your-first-server",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-where_am_i.sh",
    "1-look_in_the_shop.sh",
    "2-go_to_stock.sh",
    "3-what_is_this.sh",
    "kata.sh"
   ],
   "kata": "Name Badge"
  },
  {
   "day": 2,
   "phase": 1,
   "title": "Moving Day",
   "teaches": "make, copy, move and delete safely; globs; links",
   "dir": "phase-1-linux-and-the-shell/day-002-moving-day",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-make_folders.sh",
    "1-back_up.sh",
    "2-sort_photos.sh",
    "3-clear_drafts.sh",
    "4-signpost.sh",
    "kata.sh"
   ],
   "kata": "One of Each"
  },
  {
   "day": 3,
   "phase": 1,
   "title": "Read the Manual",
   "teaches": "manual pages, `less`, `head`, `tail`, `Tab` and `Ctrl-C`",
   "dir": "phase-1-linux-and-the-shell/day-003-read-the-manual",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-first_sales.sh",
    "1-latest_sale.sh",
    "2-how_many.sh",
    "3-skip_the_heading.sh",
    "4-biggest_first.sh",
    "kata.sh"
   ],
   "kata": "Line Seven"
  },
  {
   "day": 4,
   "phase": 1,
   "title": "Who Can Read This?",
   "teaches": "users, groups and permissions; what 640 means",
   "dir": "phase-1-linux-and-the-shell/day-004-who-can-read-this",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-make_it_run.sh",
    "1-hide_wages.sh",
    "2-share_rota.sh",
    "3-lock_the_drawer.sh",
    "4-tidy_up.sh",
    "kata.sh"
   ],
   "kata": "Say It in Numbers"
  },
  {
   "day": 5,
   "phase": 1,
   "title": "Borrow the Keys",
   "teaches": "owners, root, `sudo`, and the damage they can do",
   "dir": "phase-1-linux-and-the-shell/day-005-borrow-the-keys",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-add_group_and_user.sh",
    "1-join_the_group.sh",
    "2-hand_over_the_site.sh",
    "3-one_job_only",
    "4-install_the_rule.sh",
    "kata.sh"
   ],
   "kata": "Who Has a Real Shell?"
  },
  {
   "day": 6,
   "phase": 1,
   "title": "Pipes and Buckets",
   "teaches": "output, errors, files and pipes",
   "dir": "phase-1-linux-and-the-shell/day-006-pipes-and-buckets",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-save_the_takings.sh",
    "1-add_a_line.sh",
    "2-only_complaints.sh",
    "3-everything_together.sh",
    "4-screen_and_file.sh",
    "kata.sh"
   ],
   "kata": "How Many Sales?"
  },
  {
   "day": 7,
   "phase": 1,
   "title": "Ask the Price List",
   "teaches": "`grep`, `cut`, `sort`, `uniq`, `wc`: search, sort and count",
   "dir": "phase-1-linux-and-the-shell/day-007-ask-the-price-list",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-milk.sh",
    "1-not_dairy.sh",
    "2-suppliers.sh",
    "3-cheapest.sh",
    "4-top_supplier.sh",
    "kata.sh"
   ],
   "kata": "Shouting Labels"
  },
  {
   "day": 8,
   "phase": 1,
   "title": "Names for Things",
   "teaches": "variables, quotes, `PATH`, environment and aliases",
   "dir": "phase-1-linux-and-the-shell/day-008-names-for-things",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-greeting.sh",
    "1-dated_name.sh",
    "2-total.sh",
    "3-remember.bashrc",
    "4-safe_copy.sh",
    "kata.sh"
   ],
   "kata": "Which One Wins?"
  },
  {
   "day": 9,
   "phase": 1,
   "title": "Find the Pattern",
   "teaches": "regular expressions with `grep` and `sed`",
   "dir": "phase-1-linux-and-the-shell/day-009-find-the-pattern",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-local_numbers.sh",
    "1-order_numbers.sh",
    "2-international.sh",
    "3-new_port.sh",
    "4-no_comments.sh",
    "kata.sh"
   ],
   "kata": "Hide the Number"
  },
  {
   "day": 10,
   "phase": 1,
   "title": "Read the Visitors' Book",
   "teaches": "reading a web log with `awk`",
   "dir": "phase-1-linux-and-the-shell/day-010-read-the-visitors-book",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-visitors.sh",
    "1-missing_pages.sh",
    "2-our_fault.sh",
    "3-megabytes.sh",
    "4-by_status.sh",
    "kata.sh"
   ],
   "kata": "Rush Hour"
  },
  {
   "day": 11,
   "phase": 1,
   "title": "The Software Shop",
   "teaches": "installing and updating with `apt`; when a release ends",
   "dir": "phase-1-linux-and-the-shell/day-011-the-software-shop",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-refresh.sh",
    "1-install.sh",
    "2-who_owns.sh",
    "3-remove.sh",
    "4-freeze.sh",
    "kata.sh"
   ],
   "kata": "Is It Installed?"
  },
  {
   "day": 12,
   "phase": 1,
   "title": "Project: Who Visited Duka Letu?",
   "teaches": "everything in Phase 1 on one web log",
   "dir": "phase-1-linux-and-the-shell/day-012-project-who-visited",
   "servers": [
    "web-01"
   ],
   "files": [
    "kata.sh",
    "report.sh"
   ],
   "kata": "Robots at the Door"
  },
  {
   "day": 13,
   "phase": 2,
   "title": "Your First Real Script",
   "teaches": "the first line, exit codes, ShellCheck, Windows line endings",
   "dir": "phase-2-scripts-and-programs/day-013-your-first-real-script",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-hello.sh",
    "1-have_we_got.sh",
    "2-needs_a_file.sh",
    "3-fix_me.sh",
    "4-from_windows.sh",
    "kata.sh"
   ],
   "kata": "And, Or"
  },
  {
   "day": 14,
   "phase": 2,
   "title": "It Depends",
   "teaches": "`if`, `[[ ]]`, `case`, usage messages",
   "dir": "phase-2-scripts-and-programs/day-014-it-depends",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-open_or_closed.sh",
    "1-what_is_it.sh",
    "2-till.sh",
    "3-disk_level.sh",
    "kata.sh"
   ],
   "kata": "Delivery Fee"
  },
  {
   "day": 15,
   "phase": 2,
   "title": "Again and Again",
   "teaches": "`for`, `while`, reading a file line by line, waiting with a limit",
   "dir": "phase-2-scripts-and-programs/day-015-again-and-again",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-price_tags.sh",
    "1-rename_photos.sh",
    "2-stock_value.sh",
    "3-wait_for.sh",
    "kata.sh"
   ],
   "kata": "Dozens"
  },
  {
   "day": 16,
   "phase": 2,
   "title": "Stop When It Breaks",
   "teaches": "functions, `set -euo pipefail`, `trap`, swapping files in safely",
   "dir": "phase-2-scripts-and-programs/day-016-stop-when-it-breaks",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-stop.sh",
    "1-log.sh",
    "2-publish.sh",
    "3-count_types.sh",
    "kata.sh"
   ],
   "kata": "Try, Try Again"
  },
  {
   "day": 17,
   "phase": 2,
   "title": "Who's Running?",
   "teaches": "processes, `ps`, `top`, load and memory",
   "dir": "phase-2-scripts-and-programs/day-017-who-is-running",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-find_the_till.sh",
    "1-greediest.sh",
    "2-who_started_it.sh",
    "3-in_the_background.sh",
    "4-all_at_once.sh",
    "kata.sh"
   ],
   "kata": "Head Count"
  },
  {
   "day": 18,
   "phase": 2,
   "title": "Please Stop",
   "teaches": "signals, stopping politely, PID files",
   "dir": "phase-2-scripts-and-programs/day-018-please-stop",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-ask_nicely.sh",
    "1-force_it.sh",
    "2-ask_then_force.sh",
    "3-tidy_worker.sh",
    "4-is_it_alive.sh",
    "kata.sh"
   ],
   "kata": "Reload"
  },
  {
   "day": 19,
   "phase": 2,
   "title": "Always On",
   "teaches": "systemd services, `start` and `enable`",
   "dir": "phase-2-scripts-and-programs/day-019-always-on",
   "servers": [
    "web-01"
   ],
   "files": [
    "duka-site.service",
    "install.sh",
    "kata.conf"
   ],
   "kata": "A Small Change"
  },
  {
   "day": 20,
   "phase": 2,
   "title": "What Did It Say?",
   "teaches": "`journalctl`, priorities, keeping logs small",
   "dir": "phase-2-scripts-and-programs/day-020-what-did-it-say",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-errors_only.sh",
    "1-how_many_starts.sh",
    "2-say_it.sh",
    "3-duka.logrotate",
    "4-journal.conf",
    "kata.sh"
   ],
   "kata": "The Last Words"
  },
  {
   "day": 21,
   "phase": 2,
   "title": "Every Night at Two",
   "teaches": "cron, systemd timers, `flock`",
   "dir": "phase-2-scripts-and-programs/day-021-every-night-at-two",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-duka.crontab",
    "1-report.service",
    "1-report.timer",
    "2-install.sh",
    "kata.txt"
   ],
   "kata": "When Is That?"
  },
  {
   "day": 22,
   "phase": 2,
   "title": "Project: The Backup That Runs Itself",
   "teaches": "a backup with a check, a clean-up and a timer",
   "dir": "phase-2-scripts-and-programs/day-022-project-the-backup",
   "servers": [
    "web-01"
   ],
   "files": [
    "backup.sh",
    "duka-backup.service",
    "duka-backup.timer",
    "install.sh",
    "kata.sh",
    "restore.sh"
   ],
   "kata": "How Old Is It?"
  },
  {
   "day": 23,
   "phase": 3,
   "title": "Addresses and Doors",
   "teaches": "IP addresses, ports, `ip`, `ss`, who listens where",
   "dir": "phase-3-networks-and-ssh/day-023-addresses-and-doors",
   "servers": [
    "web-01",
    "web-02"
   ],
   "files": [
    "0-my_address.sh",
    "1-who_is_behind.sh",
    "2-open_to_all.sh",
    "3-knock.sh",
    "kata.sh"
   ],
   "kata": "Same Street?"
  },
  {
   "day": 24,
   "phase": 3,
   "title": "What's Your Name?",
   "teaches": "DNS, records, `dig`, `/etc/hosts`",
   "dir": "phase-3-networks-and-ssh/day-024-what-is-your-name",
   "servers": [
    "web-01",
    "web-02"
   ],
   "files": [
    "0-ask_dns.sh",
    "1-add_name.sh",
    "2-same_answer.sh",
    "3-dukaletu.zone",
    "kata.sh"
   ],
   "kata": "Every Kind"
  },
  {
   "day": 25,
   "phase": 3,
   "title": "How Data Travels",
   "teaches": "layers, TCP, UDP, handshakes, `nc`",
   "dir": "phase-3-networks-and-ssh/day-025-how-data-travels",
   "servers": [
    "web-01",
    "web-02"
   ],
   "files": [
    "0-by_hand.sh",
    "1-leaflet.sh",
    "2-open_calls.sh",
    "3-layers.txt",
    "kata.sh"
   ],
   "kata": "Where Did the Time Go?"
  },
  {
   "day": 26,
   "phase": 3,
   "title": "Talk to a Website",
   "teaches": "HTTP with `curl`: methods, headers, codes, JSON",
   "dir": "phase-3-networks-and-ssh/day-026-talk-to-a-website",
   "servers": [
    "web-01",
    "web-02"
   ],
   "files": [
    "0-status.sh",
    "1-names.sh",
    "2-order.sh",
    "3-orders.sh",
    "4-where_did_it_go.sh",
    "kata.sh"
   ],
   "kata": "The Dearest Thing"
  },
  {
   "day": 27,
   "phase": 3,
   "title": "Keys, Not Passwords",
   "teaches": "SSH keys, passphrases, fingerprints",
   "dir": "phase-3-networks-and-ssh/day-027-keys-not-passwords",
   "servers": [
    "admin-01",
    "web-01",
    "web-02"
   ],
   "files": [
    "0-make_key.sh",
    "1-give_key.sh",
    "2-ssh_config",
    "3-ask_everyone.sh",
    "kata.sh"
   ],
   "kata": "Take Back the Key"
  },
  {
   "day": 28,
   "phase": 3,
   "title": "A Safer Front Door",
   "teaches": "`scp`, `rsync`, tunnels, a safer SSH server",
   "dir": "phase-3-networks-and-ssh/day-028-a-safer-front-door",
   "servers": [
    "web-01",
    "web-02"
   ],
   "files": [
    "0-push_site.sh",
    "1-hardening.conf",
    "2-apply.sh",
    "3-tunnel.sh",
    "kata_config"
   ],
   "kata": "Through the Gate"
  },
  {
   "day": 29,
   "phase": 3,
   "title": "Lock the Other Doors",
   "teaches": "the `ufw` firewall, and not locking yourself out",
   "dir": "phase-3-networks-and-ssh/day-029-lock-the-other-doors",
   "servers": [
    "web-01",
    "web-02",
    "lb-01"
   ],
   "files": [
    "0-firewall.sh",
    "1-only_from.sh",
    "2-close_it.sh",
    "3-slow_down.sh",
    "kata.sh"
   ],
   "kata": "The Door List"
  },
  {
   "day": 30,
   "phase": 3,
   "title": "Watch the Wire",
   "teaches": "`tcpdump`, and why passwords need encryption",
   "dir": "phase-3-networks-and-ssh/day-030-watch-the-wire",
   "servers": [
    "web-01"
   ],
   "files": [
    "0-listen.sh",
    "1-read_the_password.sh",
    "2-count_calls.sh",
    "3-who_is_guessing.sh",
    "kata.sh"
   ],
   "kata": "What Do They Try?"
  },
  {
   "day": 31,
   "phase": 3,
   "title": "Project: Follow the Request",
   "teaches": "finding which step of a request is broken",
   "dir": "phase-3-networks-and-ssh/day-031-project-follow-the-request",
   "servers": [
    "web-01",
    "web-02"
   ],
   "files": [
    "kata.txt",
    "trace.sh"
   ],
   "kata": "Put It in Order"
  },
  {
   "day": 32,
   "phase": 4,
   "title": "Open for Business",
   "teaches": "the first Nginx site, `nginx -t`, reload",
   "dir": "phase-4-web-servers/day-032-open-for-business",
   "servers": [
    "web-01"
   ],
   "files": [
    "duka.conf",
    "install.sh",
    "kata.conf"
   ],
   "kata": "Who Answered?"
  },
  {
   "day": 33,
   "phase": 4,
   "title": "Many Shops, One Server",
   "teaches": "several sites, redirects, a friendly 404 page",
   "dir": "phase-4-web-servers/day-033-many-shops-one-server",
   "servers": [
    "web-01"
   ],
   "files": [
    "kata.conf",
    "sites.conf"
   ],
   "kata": "Pictures Don't Change"
  },
  {
   "day": 34,
   "phase": 4,
   "title": "The Kitchen",
   "teaches": "a Python app with Gunicorn and systemd",
   "dir": "phase-4-web-servers/day-034-the-kitchen",
   "servers": [
    "web-01"
   ],
   "files": [
    "duka.env",
    "duka.service",
    "install.sh",
    "kata.conf"
   ],
   "kata": "A Smaller Cage"
  },
  {
   "day": 35,
   "phase": 4,
   "title": "The Waiter",
   "teaches": "Nginx as a reverse proxy, 502 and 504",
   "dir": "phase-4-web-servers/day-035-the-waiter",
   "servers": [
    "web-01"
   ],
   "files": [
    "kata.conf",
    "shop.conf"
   ],
   "kata": "One at a Time, Please"
  },
  {
   "day": 36,
   "phase": 4,
   "title": "The Padlock",
   "teaches": "certificates, TLS, making your own",
   "dir": "phase-4-web-servers/day-036-the-padlock",
   "servers": [
    "web-01"
   ],
   "files": [
    "duka.conf",
    "kata.sh",
    "make-cert.sh"
   ],
   "kata": "How Long Have We Got?"
  },
  {
   "day": 37,
   "phase": 4,
   "title": "A Certificate That Renews Itself",
   "teaches": "Let's Encrypt with Certbot, against a practice server",
   "dir": "phase-4-web-servers/day-037-a-certificate-that-renews-itself",
   "servers": [
    "acme-01",
    "web-01"
   ],
   "files": [
    "0-http.conf",
    "1-get-cert.sh",
    "2-https.conf",
    "3-reload-nginx.sh",
    "4-install.sh",
    "kata.sh"
   ],
   "kata": "Did the Hook Run?"
  },
  {
   "day": 38,
   "phase": 4,
   "title": "Two Servers, One Door",
   "teaches": "HAProxy, sharing visitors between two servers",
   "dir": "phase-4-web-servers/day-038-two-servers-one-door",
   "servers": [
    "web-01",
    "web-02",
    "lb-01"
   ],
   "files": [
    "haproxy.cfg",
    "install.sh",
    "kata.cfg"
   ],
   "kata": "The Bigger Sister"
  },
  {
   "day": 39,
   "phase": 4,
   "title": "Are You Really Well?",
   "teaches": "health checks, HTTPS at the load balancer, taking a server out",
   "dir": "phase-4-web-servers/day-039-are-you-really-well",
   "servers": [
    "web-01",
    "web-02",
    "lb-01"
   ],
   "files": [
    "haproxy.cfg",
    "install.sh",
    "kata.sh"
   ],
   "kata": "Close for Repairs"
  },
  {
   "day": 40,
   "phase": 4,
   "title": "What Breaks Everything?",
   "teaches": "drawing a system, single points of failure, availability",
   "dir": "phase-4-web-servers/day-040-what-breaks-everything",
   "servers": [
    "web-01"
   ],
   "files": [
    "better.mmd",
    "kata.txt",
    "spof.txt",
    "why.md"
   ],
   "kata": "The Sums"
  },
  {
   "day": 41,
   "phase": 4,
   "title": "A Robot Customer",
   "teaches": "a Python script that tests the shop through its API",
   "dir": "phase-4-web-servers/day-041-a-robot-customer",
   "servers": [
    "web-01"
   ],
   "files": [
    "check_shop.py",
    "export_orders.py",
    "kata.py"
   ],
   "kata": "Best Seller"
  },
  {
   "day": 42,
   "phase": 4,
   "title": "Project: The Shop That Stays Open",
   "teaches": "a whole system, tested by breaking it",
   "dir": "phase-4-web-servers/day-042-project-the-shop-that-stays-open",
   "servers": [
    "web-01",
    "web-02",
    "lb-01"
   ],
   "files": [
    "RUNBOOK.md",
    "check.sh",
    "duka.env",
    "duka.service",
    "haproxy.cfg",
    "setup-lb.sh",
    "setup-web.sh",
    "web-nginx.conf"
   ],
   "kata": "One Page for the Next Person"
  },
  {
   "day": 43,
   "phase": 5,
   "title": "One List of Orders",
   "teaches": "MySQL with the least access needed",
   "dir": "phase-5-data-and-monitoring/day-043-one-list-of-orders",
   "servers": [
    "db-01",
    "web-01"
   ],
   "files": [
    "0-duka.cnf",
    "1-setup-db.sh",
    "2-connect.sh",
    "kata.sql"
   ],
   "kata": "Read-Only Rehema"
  },
  {
   "day": 44,
   "phase": 5,
   "title": "Prove It",
   "teaches": "`mysqldump`, restoring, point-in-time recovery",
   "dir": "phase-5-data-and-monitoring/day-044-prove-it",
   "servers": [
    "db-01"
   ],
   "files": [
    "backup-db.sh",
    "check-backup.sh",
    "kata.sh",
    "restore-db.sh"
   ],
   "kata": "16:40"
  },
  {
   "day": 45,
   "phase": 5,
   "title": "The Understudy",
   "teaches": "a second copy that follows the first: replication",
   "dir": "phase-5-data-and-monitoring/day-045-the-understudy",
   "servers": [
    "db-02",
    "db-01"
   ],
   "files": [
    "1-make-source.sh",
    "2-make-replica.sh",
    "3-is_it_copying.sh",
    "kata.sh",
    "replica.cnf",
    "source.cnf"
   ],
   "kata": "The Lead Is Ill"
  },
  {
   "day": 46,
   "phase": 5,
   "title": "Take Its Temperature",
   "teaches": "metrics with Prometheus, PromQL",
   "dir": "phase-5-data-and-monitoring/day-046-take-its-temperature",
   "servers": [
    "mon-01",
    "web-01"
   ],
   "files": [
    "install.sh",
    "kata.txt",
    "prometheus.service",
    "prometheus.yml",
    "queries.txt"
   ],
   "kata": "Will It Fill Up?"
  },
  {
   "day": 47,
   "phase": 5,
   "title": "Ring the Bell",
   "teaches": "alert rules, Alertmanager, a Grafana dashboard",
   "dir": "phase-5-data-and-monitoring/day-047-ring-the-bell",
   "servers": [
    "mon-01",
    "web-01"
   ],
   "files": [
    "alertmanager.yml",
    "alerts.yml",
    "dashboard.json",
    "datasource.yml",
    "install.sh",
    "kata.txt"
   ],
   "kata": "Sort the Alarms"
  },
  {
   "day": 48,
   "phase": 5,
   "title": "Four Broken Shops",
   "teaches": "a method for repairs, and four servers to repair",
   "dir": "phase-5-data-and-monitoring/day-048-four-broken-shops",
   "servers": [
    "kisumu",
    "nakuru",
    "eldoret",
    "thika"
   ],
   "files": [
    "causes.txt",
    "eldoret.sh",
    "kata.sh",
    "kisumu.sh",
    "nakuru.sh",
    "thika.sh"
   ],
   "kata": "Which Step?"
  },
  {
   "day": 49,
   "phase": 5,
   "title": "No Clues",
   "teaches": "`strace`, file limits, crowds, a full disk",
   "dir": "phase-5-data-and-monitoring/day-049-no-clues",
   "servers": [
    "web-01"
   ],
   "files": [
    "1-price-sync.sh",
    "2-crowd.conf",
    "2-crowd.sh",
    "3-ghost.sh",
    "kata.sh"
   ],
   "kata": "Ghost Hunter"
  },
  {
   "day": 50,
   "phase": 5,
   "title": "Project: The Outage",
   "teaches": "an outage from alarm to postmortem",
   "dir": "phase-5-data-and-monitoring/day-050-project-the-outage",
   "servers": [
    "lb-01",
    "web-01",
    "web-02",
    "db-01"
   ],
   "files": [
    "POSTMORTEM.md",
    "check-shop.sh",
    "fix.sh",
    "kata.txt"
   ],
   "kata": "Rewrite the Blame"
  },
  {
   "day": 51,
   "phase": 6,
   "title": "Write It Down",
   "teaches": "server settings in Git, going back, finding drift",
   "dir": "phase-6-automate-it/day-051-write-it-down",
   "servers": [
    "web-01"
   ],
   "files": [
    "1-start-repo.sh",
    "2-deploy.sh",
    "kata.sh"
   ],
   "kata": "Undo"
  },
  {
   "day": 52,
   "phase": 6,
   "title": "Say What You Want",
   "teaches": "the first Ansible playbook, running it twice",
   "dir": "phase-6-automate-it/day-052-say-what-you-want",
   "servers": [
    "control-01",
    "web-01",
    "web-02"
   ],
   "files": [
    "ansible.cfg",
    "duka.conf",
    "index.html",
    "inventory.yml",
    "kata.yml",
    "site.yml",
    "wanjiru.pub"
   ],
   "kata": "Staff Changes"
  },
  {
   "day": 53,
   "phase": 6,
   "title": "Fill In the Blanks",
   "teaches": "templates, variables, handlers, checking before reloading",
   "dir": "phase-6-automate-it/day-053-fill-in-the-blanks",
   "servers": [
    "control-01",
    "web-01",
    "web-02",
    "lb-01"
   ],
   "files": [
    "ansible.cfg",
    "group_vars/web.yml",
    "haproxy.cfg.j2",
    "inventory.yml",
    "kata.yml",
    "shops.conf.j2",
    "site.yml"
   ],
   "kata": "The Door Knows Everyone"
  },
  {
   "day": 54,
   "phase": 6,
   "title": "Secrets and Boxes",
   "teaches": "roles, and secrets with Ansible Vault",
   "dir": "phase-6-automate-it/day-054-secrets-and-boxes",
   "servers": [
    "control-01",
    "web-01",
    "web-02"
   ],
   "files": [
    "ansible.cfg",
    "group_vars/web.yml",
    "host_vars/web-02.yml",
    "inventory.yml",
    "kata.sh",
    "roles/shop/defaults/main.yml",
    "roles/shop/handlers/main.yml",
    "roles/shop/tasks/main.yml",
    "roles/shop/templates/duka.env.j2",
    "roles/shop/templates/duka.service.j2",
    "site.yml"
   ],
   "kata": "Leak Check"
  },
  {
   "day": 55,
   "phase": 6,
   "title": "Read It in Puppet",
   "teaches": "reading Puppet, for a job that uses it",
   "dir": "phase-6-automate-it/day-055-read-it-in-puppet",
   "servers": [
    "web-01"
   ],
   "files": [
    "answers.txt",
    "broken.pp",
    "duka.conf",
    "given.pp",
    "kata.pp",
    "site.pp"
   ],
   "kata": "Once Is Enough"
  },
  {
   "day": 56,
   "phase": 6,
   "title": "Ask for Servers",
   "teaches": "infrastructure as code with OpenTofu (Terraform's free sibling)",
   "dir": "phase-6-automate-it/day-056-ask-for-servers",
   "servers": [
    "web-01"
   ],
   "files": [
    "kata.sh",
    "main.tf"
   ],
   "kata": "In Step?"
  },
  {
   "day": 57,
   "phase": 6,
   "title": "The Memory and the Mould",
   "teaches": "state, variables and modules",
   "dir": "phase-6-automate-it/day-057-the-memory-and-the-mould",
   "servers": [
    "web-01"
   ],
   "files": [
    ".gitignore",
    "kata/main.tf",
    "main.tf",
    "modules/server/main.tf",
    "outputs.tf",
    "shop.tftest.hcl",
    "variables.tf",
    "versions.tf"
   ],
   "kata": "A New Name, the Same Thing"
  },
  {
   "day": 58,
   "phase": 6,
   "title": "Project: From Nothing",
   "teaches": "all of it, from empty servers",
   "dir": "phase-6-automate-it/day-058-project-from-nothing",
   "servers": [
    "control-01",
    "db-01",
    "web-01",
    "web-02",
    "lb-01"
   ],
   "files": [
    "ansible.cfg",
    "backup.sql",
    "group_vars/all.yml",
    "inventory.yml",
    "kata.yml",
    "rebuild.sh",
    "roles/database/files/zz-duka.cnf",
    "roles/database/handlers/main.yml",
    "roles/database/tasks/main.yml",
    "roles/door/handlers/main.yml",
    "roles/door/tasks/main.yml",
    "roles/door/templates/haproxy.cfg.j2",
    "roles/firewall/defaults/main.yml",
    "roles/firewall/tasks/main.yml",
    "roles/shop/defaults/main.yml",
    "roles/shop/handlers/main.yml",
    "roles/shop/tasks/main.yml",
    "roles/shop/templates/duka.env.j2",
    "roles/shop/templates/duka.service.j2",
    "site.yml"
   ],
   "kata": "One at a Time"
  },
  {
   "day": 59,
   "phase": 7,
   "title": "What a Container Is",
   "teaches": "what a container really is, ports, volumes",
   "dir": "phase-7-containers-and-delivery/day-059-what-a-container-is",
   "servers": [],
   "files": [
    "1-page.sh",
    "2-notes.sh",
    "3-locked.sh",
    "kata.sh",
    "page/index.html"
   ],
   "kata": "The Inspector"
  },
  {
   "day": 60,
   "phase": 7,
   "title": "Pack the Shop",
   "teaches": "a small, safe Dockerfile, not run as root",
   "dir": "phase-7-containers-and-delivery/day-060-pack-the-shop",
   "servers": [],
   "files": [
    ".dockerignore",
    "Dockerfile",
    "duka.py",
    "kata/Dockerfile",
    "kata/make.py",
    "kata/products.csv",
    "requirements.txt"
   ],
   "kata": "Leave the Tools at Home"
  },
  {
   "day": 61,
   "phase": 7,
   "title": "The Whole Shop in One File",
   "teaches": "the whole shop with Docker Compose",
   "dir": "phase-7-containers-and-delivery/day-061-the-whole-shop-in-one-file",
   "servers": [],
   "files": [
    ".env.example",
    "compose.yaml",
    "door.conf",
    "kata.sh",
    "schema.sql",
    "shop/.dockerignore",
    "shop/Dockerfile",
    "shop/duka.py",
    "shop/requirements.txt",
    "users.sh"
   ],
   "kata": "Take the Orders Home"
  },
  {
   "day": 62,
   "phase": 7,
   "title": "A Robot That Checks",
   "teaches": "tests, and GitHub Actions that run them",
   "dir": "phase-7-containers-and-delivery/day-062-a-robot-that-checks",
   "servers": [],
   "files": [
    ".github/workflows/test.yml",
    "ci.sh",
    "duka.py",
    "kata.sh",
    "requirements.txt",
    "test_shop.py"
   ],
   "kata": "Pinned?"
  },
  {
   "day": 63,
   "phase": 7,
   "title": "There and Back",
   "teaches": "versions, deploying, and undoing a deploy",
   "dir": "phase-7-containers-and-delivery/day-063-there-and-back",
   "servers": [],
   "files": [
    ".github/workflows/release.yml",
    "compose.yaml",
    "deploy.sh",
    "kata.sh",
    "release.sh",
    "rollback.sh",
    "shop/.dockerignore",
    "shop/Dockerfile",
    "shop/duka.py",
    "shop/requirements.txt"
   ],
   "kata": "Tidy the Shelf"
  },
  {
   "day": 64,
   "phase": 7,
   "title": "Project: Push, and It's Live",
   "teaches": "`git push`, checked and switched over",
   "dir": "phase-7-containers-and-delivery/day-064-project-push-and-it-is-live",
   "servers": [
    "dev-01",
    "web-01"
   ],
   "files": [
    "duka.service",
    "kata.sh",
    "post-receive",
    "setup-server.sh"
   ],
   "kata": "Which One Is Live?"
  },
  {
   "day": 65,
   "phase": 8,
   "title": "The Harbour Master",
   "teaches": "a cluster on your laptop, pods and deployments",
   "dir": "phase-8-kubernetes-and-the-cloud/day-065-the-harbour-master",
   "servers": [],
   "files": [
    "count.sh",
    "kata.yaml",
    "shop.yaml"
   ],
   "kata": "Every Night at Two"
  },
  {
   "day": 66,
   "phase": 8,
   "title": "One Address for Many",
   "teaches": "services, settings, secrets, network rules",
   "dir": "phase-8-kubernetes-and-the-cloud/day-066-one-address-for-many",
   "servers": [],
   "files": [
    "config.yaml",
    "deploy.sh",
    "kata.yaml",
    "policy.yaml",
    "secret.sh",
    "shop.yaml"
   ],
   "kata": "What Must Stay"
  },
  {
   "day": 67,
   "phase": 8,
   "title": "Change the Tyre While Driving",
   "teaches": "health checks, updates nobody notices, rollbacks",
   "dir": "phase-8-kubernetes-and-the-cloud/day-067-change-the-tyre-while-driving",
   "servers": [],
   "files": [
    "kata.yaml",
    "shop.yaml",
    "update.sh"
   ],
   "kata": "Never Both"
  },
  {
   "day": 68,
   "phase": 8,
   "title": "Rented by the Hour",
   "teaches": "what the cloud rents out, who's responsible, no surprise bills",
   "dir": "phase-8-kubernetes-and-the-cloud/day-068-rented-by-the-hour",
   "servers": [
    "web-01"
   ],
   "files": [
    "answers.txt",
    "bill.sh",
    "kata.sh",
    "plan.csv",
    "prices.csv"
   ],
   "kata": "Before the Invoice"
  },
  {
   "day": 69,
   "phase": 8,
   "title": "Look at It Like a Thief",
   "teaches": "finding and repairing security holes, and waste",
   "dir": "phase-8-kubernetes-and-the-cloud/day-069-look-at-it-like-a-thief",
   "servers": [
    "office-01",
    "web-01"
   ],
   "files": [
    "REVIEW.md",
    "audit.sh",
    "harden.sh",
    "kata.sh",
    "staff.txt",
    "usage.csv"
   ],
   "kata": "Paying for Nothing"
  },
  {
   "day": 70,
   "phase": 8,
   "title": "Final Project: Soko Safi",
   "teaches": "everything, from a brief without steps",
   "dir": "phase-8-kubernetes-and-the-cloud/day-070-final-project-soko-safi",
   "servers": [
    "control-01",
    "db-01",
    "web-01",
    "web-02",
    "lb-01",
    "mon-01"
   ],
   "files": [
    "RUNBOOK.md",
    "ansible.cfg",
    "build.sh",
    "group_vars/all.yml",
    "inventory.yml",
    "kata.txt",
    "roles/backup/files/shop-backup",
    "roles/backup/files/shop-backup.service",
    "roles/backup/files/shop-backup.timer",
    "roles/backup/tasks/main.yml",
    "roles/database/files/zz-duka.cnf",
    "roles/database/handlers/main.yml",
    "roles/database/tasks/main.yml",
    "roles/door/defaults/main.yml",
    "roles/door/handlers/main.yml",
    "roles/door/tasks/main.yml",
    "roles/door/templates/haproxy.cfg.j2",
    "roles/firewall/defaults/main.yml",
    "roles/firewall/tasks/main.yml",
    "roles/monitoring/files/alerts.yml",
    "roles/monitoring/files/prometheus.service",
    "roles/monitoring/handlers/main.yml",
    "roles/monitoring/tasks/main.yml",
    "roles/monitoring/templates/prometheus.yml.j2",
    "roles/shop/defaults/main.yml",
    "roles/shop/handlers/main.yml",
    "roles/shop/tasks/main.yml",
    "roles/shop/templates/duka.env.j2",
    "roles/shop/templates/duka.service.j2",
    "schema.sql",
    "site.yml",
    "update.sh",
    "update.yml"
   ],
   "kata": "Tell It"
  }
 ],
 "guides": [
  {
   "path": "README.md",
   "title": "About the course, and setting up"
  },
  {
   "path": "SYLLABUS.md",
   "title": "All seventy days"
  },
  {
   "path": "GLOSSARY.md",
   "title": "Glossary"
  },
  {
   "path": "CODING-RULES.md",
   "title": "How we write things"
  },
  {
   "path": "WORKING-WITH-AI.md",
   "title": "Learning with AI tools"
  },
  {
   "path": "SOURCES.md",
   "title": "Sources"
  },
  {
   "path": "phase-1-linux-and-the-shell/README.md",
   "title": "Phase 1: Linux and the shell"
  },
  {
   "path": "phase-2-scripts-and-programs/README.md",
   "title": "Phase 2: Scripts and running programs"
  },
  {
   "path": "phase-3-networks-and-ssh/README.md",
   "title": "Phase 3: Networks and SSH"
  },
  {
   "path": "phase-4-web-servers/README.md",
   "title": "Phase 4: Web servers"
  },
  {
   "path": "phase-5-data-and-monitoring/README.md",
   "title": "Phase 5: Data, monitoring and fixing things"
  },
  {
   "path": "phase-6-automate-it/README.md",
   "title": "Phase 6: Automate it"
  },
  {
   "path": "phase-7-containers-and-delivery/README.md",
   "title": "Phase 7: Containers and delivery"
  },
  {
   "path": "phase-8-kubernetes-and-the-cloud/README.md",
   "title": "Phase 8: Kubernetes, the cloud and the finish"
  }
 ]
};
