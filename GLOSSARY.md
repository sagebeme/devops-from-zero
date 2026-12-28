# Glossary

Every word is explained in the lesson where you first need it. Here it is again, in one sentence, with the day in brackets.

## A–C

- **alert**: a rule that rings when a number is wrong for a certain time (47)
- **Ansible**: a program that logs in to your servers and makes them the way you've written down (52)
- **availability**: the part of the time that something works. 99.9% still allows almost nine hours a year of being down (40)
- **backend**: in HAProxy, the group of servers behind the door (38)
- **backup**: a copy to go back to. It counts only after you've restored it once (22, 44)
- **base64**: a way of writing any data with plain letters. It hides nothing (30)
- **binary log**: MySQL's diary of every change, used for replicas and for going back to a moment (44, 45)
- **certificate**: a file that says "this key belongs to this name", signed by somebody browsers trust (36)
- **Chef**: a tool like Ansible and Puppet, where you write recipes in Ruby. Not used in this course
- **CI** (continuous integration): a machine tests every change (62)
- **cluster**: several machines that are used as one (65)
- **commit**: one saved step in Git, with a message (51)
- **Compose**: Docker's way of starting several containers from one file (61)
- **container**: a program with its own files and its own view of the machine, sharing the machine's kernel (59)
- **cron**: the old and simple way to run something at set times (21)

## D–F

- **deploy**: put a new version where the customers use it (63)
- **DNS**: the internet's phone book, from names to addresses (24)
- **Docker Swarm**: Docker's own, simpler rival to Kubernetes. Little used today, and not in this course
- **Dockerfile**: the recipe for an image (60)
- **drift**: when a server is no longer what's written down (51)
- **encryption**: mixing up data so that only somebody with the key can read it (30, 36)
- **environment variable**: a named value a program gets when it starts (8)
- **exit code**: the number a command ends with. 0 is good, everything else isn't (13)
- **fact**: something Ansible finds out about a server, such as its address (58)
- **file descriptor**: the number of an open file in a program. There's a limit (49)
- **firewall**: the rules for who may knock at which port (29)

## G–K

- **Git**: keeps every version of your files, and who changed what (51)
- **glob**: `*`, `?` and `[ab]` in file names (2)
- **Grafana**: draws the pictures for the numbers in Prometheus (47)
- **Gunicorn**: runs a Python web program with several workers (34)
- **handler**: an Ansible task that runs only when something has changed (53)
- **HAProxy**: a load balancer (38)
- **health check**: asking a server every few seconds whether it's well (39)
- **HTTP**: the language of browsers and web servers. **HTTPS** is the same, encrypted (26, 36)
- **idempotent**: running it twice is the same as running it once (52)
- **image**: a packed program with everything it needs. A container is started from it (59)
- **inventory**: Ansible's list of servers (52)
- **IP address**: a machine's number in the network (23)
- **Jenkins**: an older, self-hosted program for CI and deploys, still found in many companies. This course uses GitHub Actions
- **journal**: where systemd keeps what programs say (20)
- **JSON**: a way of writing data that programs and people can read (26)
- **kernel**: the heart of Linux, which shares out processor, memory and disk
- **key pair**: a private key you keep and a public key you give away (27)
- **Kubernetes**: runs containers on many machines, and replaces the ones that die (65)

## L–O

- **label**: a name-and-value note on a metric or a Kubernetes object (46, 65)
- **least privilege**: everybody gets only the rights they need (43)
- **load balancer**: the front door that shares visitors between servers (38)
- **localhost**: this machine itself, `127.0.0.1` (23)
- **metric**: a number about a system, measured again and again (46)
- **microservices**: several small programs, each with its own job, that talk over a network (61)
- **module**: in Ansible, a tool for one kind of thing (52). In OpenTofu, a mould for things that belong together (57)
- **monolith**: one program that does everything. Often the right choice (61)
- **Nagios**: an older monitoring program that checks and rings. This course uses Prometheus
- **Nginx**: a web server, and a reverse proxy (32, 35)
- **OpenTofu**: orders servers and other things from a file. The free sibling of Terraform (56)

## P–R

- **permissions**: who may read, write and run a file (4)
- **PID**: a running program's number (17)
- **pipe**: `|`, one command's output becomes the next one's input (6)
- **playbook**: Ansible's list of what should be true, on which servers (52)
- **pod**: the smallest thing Kubernetes runs: one container, or a few that belong together (65)
- **port**: a numbered door on a machine (23)
- **postmortem**: what happened, why, and what we'll change, without blaming anyone (50)
- **process**: a program that's running (17)
- **Prometheus**: visits your servers every few seconds and writes down their numbers (46)
- **Puppet**: a tool like Ansible, with a program living on each server (55)
- **regular expression**: a pattern for text (9)
- **replica**: a second database that follows the first (45), or one of several equal pods (65)
- **repository**, **repo**: a folder that Git looks after (51)
- **reverse proxy**: a server that takes requests and passes them on to a program behind it (35)
- **role**: a box of Ansible tasks that belong together (54)
- **rollback**: going back to the version before (63)
- **root**: the user who may do everything (5)

## S–Z

- **scraping**: how Prometheus collects its numbers (46)
- **shell**: the program that reads what you type and runs it. Ours is Bash (1)
- **signal**: a short message to a running program, such as "please stop" (18)
- **single point of failure**: the one thing that takes everything down with it (40)
- **SSH**: a safe way to work on another machine (27)
- **state**: OpenTofu's memory of what it has made (57)
- **sudo**: run one command as root (5)
- **symbolic link**: a file that only points to another one (2)
- **systemd**: starts and looks after the programs on a Linux server (19)
- **TCP**: sends data so that it all arrives, in order. **UDP** just sends it (25)
- **template**: a file with gaps, filled in for each server (53)
- **Terraform**: the program OpenTofu was made from. Almost the same language (56)
- **TLS**: the encryption in HTTPS (36)
- **timer**: systemd's cron (21)
- **unit file**: describes a service for systemd (19)
- **Vagrant**: makes practice virtual machines from a file. Our practice servers are containers, which start faster
- **virtual machine**: a whole pretend computer with its own kernel (59)
- **volume**: a place for a container's data that stays when the container goes (59)
- **YAML**: a file format where the spaces at the start of a line matter (46)
- **zombie**: a process that has ended, but whose parent hasn't noticed yet (17)
