# DevOps from Zero

A free 70-day course for complete beginners: from your very first Linux command to a shop that runs on several servers, repairs itself, and updates itself when you push new code. About an hour a day.

You don't need to know anything before Day 1. If you can open a file and type, you can start.

**DevOps** is the work between writing a program and people using it: setting up the servers, getting new versions onto them safely, watching over them, and repairing them when they break.

## What you'll be able to do

- Work on a Linux server without a mouse, and write scripts that stop when something goes wrong
- Follow a web page from the browser to the database, and find the step that's broken
- Run a website on two servers with HTTPS, so that nobody notices when one dies
- Back up a database, and *prove* that the backup works
- See how your servers are doing, and be called before the customers complain
- Rebuild every server from nothing with one command
- Test and deliver new versions by machine, and go back when one is bad
- Do the basics of Kubernetes, and rent from a cloud without a surprise bill

## The story

You are Amina. You look after the servers of **Duka Letu**, a small made-up grocery shop in Nakuru that's just gone online. Wanjiru writes the website, Otieno helps on Saturdays, and the owner asks questions. It starts as one page on one server. The shop grows, and things break. Each day has one job.

## The eight phases

| Phase | Days | It ends with |
|---|---|---|
| [1. Linux and the shell](phase-1-linux-and-the-shell/README.md) | 1–12 | a report on who visited the shop |
| [2. Scripts and running programs](phase-2-scripts-and-programs/README.md) | 13–22 | a backup that runs itself |
| [3. Networks and SSH](phase-3-networks-and-ssh/README.md) | 23–31 | one request, followed from start to finish |
| [4. Web servers](phase-4-web-servers/README.md) | 32–42 | the shop on two servers, surviving the loss of one |
| [5. Data, monitoring and fixing things](phase-5-data-and-monitoring/README.md) | 43–50 | an outage, repaired and written up |
| [6. Automate it](phase-6-automate-it/README.md) | 51–58 | every server rebuilt with one command |
| [7. Containers and delivery](phase-7-containers-and-delivery/README.md) | 59–64 | push your code, and the shop updates itself |
| [8. Kubernetes, the cloud and the finish](phase-8-kubernetes-and-the-cloud/README.md) | 65–70 | a second shop, from a one-page letter |

[SYLLABUS.md](SYLLABUS.md) lists all seventy days. A word you've forgotten is in [GLOSSARY.md](GLOSSARY.md).

## The practice servers

Every "server" in this course is a throwaway **container**: a closed-off little Linux inside your laptop. You can delete everything in it and start again in seconds. Nothing you do in there changes your own computer, and nothing costs money.

From Day 59 to Day 67 you work with Docker itself, on your laptop. Those lessons say so, and everything they start can be removed again.

Lessons use these labels:

| Label | Means |
|---|---|
| *(no label)* | Safe. It happens in a practice server |
| **Careful** | Fine here, but on a real machine it could lock you out or delete something |
| **Needs an account**, **Paid** | Always optional, and there's a free way beside it |
| **Not tested** | We couldn't run this part ourselves, and say why |

## Setting up

You need a computer with 8 GB of memory, about 10 GB of free disk space (25 GB on Windows or a Mac), and an internet connection for the first start of each phase.

The course runs on Linux. If you have Windows or a Mac, you first make a small Ubuntu Linux inside your computer, and work in there. **Start with your own system, and skip the others:**

- [If you use Windows](#if-you-use-windows)
- [If you use a Mac](#if-you-use-a-mac)
- [If you use Ubuntu](#if-you-use-ubuntu), or Linux Mint
- [If you use Debian](#if-you-use-debian)
- [If you use Arch](#if-you-use-arch), or Manjaro or EndeavourOS
- [If you use another Linux](#if-you-use-another-linux)

**What we've tested:** all seventy days on Ubuntu, and the installation on Ubuntu, Debian and Arch. The Windows and Mac steps come from Microsoft's and Canonical's own instructions. We haven't tried them ourselves.

**Before you start: what this changes on your computer.** This part is on your real computer, not in a practice server. It:

- installs a few programs: Git, Python, `curl` and Docker, and on Windows or a Mac a small Ubuntu to hold them
- on Ubuntu and Debian: adds Docker's address to the places your system gets programs from
- lets your user run Docker without a password, which is as powerful as being the administrator
- makes one folder, `devops-from-zero`, and lets Docker use up to about 10 GB of disk

It doesn't change or delete your own files. Is it a work computer? Ask first. [Undoing it](#undoing-it) is further down.

In the commands, `sudo` means "do this as the administrator". It asks for your password, and shows nothing while you type it. That's normal.

### If you use Windows

You need Windows 11, or Windows 10 version 2004 or later. **WSL** is Microsoft's own way to run Linux inside Windows.

1. Save your work: you'll restart soon. Click Start, type `PowerShell`, right-click it and choose **Run as administrator**. Type this, and restart the computer when it's done:

   ```powershell
   wsl --install
   ```

2. Open **Ubuntu** from the Start menu. The first time, it asks you to think of a user name and a password. They're only for Ubuntu, and they're the ones `sudo` wants.
3. In that Ubuntu window, go to your Linux home folder. Everything works better there than in Windows' own folders:

   ```bash
   cd ~
   ```

4. Stay in that window, and do [If you use Ubuntu](#if-you-use-ubuntu).

**From now on, "your laptop" in the lessons means this Ubuntu window**, and every command goes there, not in PowerShell. To open the folder you're in with Windows' own editors, type `explorer.exe .` (with the dot).

Do you have Docker Desktop already? Then don't install Docker again: switch on Ubuntu in its settings, under Resources, WSL integration, and install only the tools.

### If you use a Mac

You need macOS 14 or later. **Multipass** is a free program from the makers of Ubuntu that runs an Ubuntu inside your Mac. Docker Desktop alone isn't enough: some lessons need a real Linux around Docker.

1. Download Multipass from [its own page](https://canonical.com/multipass/install), and install it like any other program.
2. Open **Terminal** (`Cmd`+`Space`, then type `Terminal`). This makes an Ubuntu called `devops`, which may use 4 GB of memory and 25 GB of disk. It takes a few minutes. Does your Mac have 16 GB of memory or more? Then write `8G` instead of `4G`.

   ```bash
   multipass launch --name devops --cpus 2 --memory 4G --disk 25G
   ```

3. Go in. The start of the line changes to `ubuntu@devops`:

   ```bash
   multipass shell devops
   ```

4. Stay in there, and do [If you use Ubuntu](#if-you-use-ubuntu).

**From now on, "your laptop" in the lessons means this Ubuntu**, and every command goes there. Type `multipass shell devops` whenever you open a new Terminal. To write your answers, use an editor inside Ubuntu, such as `nano FILE`.

### If you use Ubuntu

This is for 22.04 and later, and for Linux Mint 21 and later. Open a terminal (`Ctrl`+`Alt`+`T`), unless you're in one already.

**The tools.** The first line refreshes the list of programs, and the second installs three small ones:

```bash
sudo apt update
sudo apt install git python3-venv curl
```

**Docker** runs the practice servers. Maybe you have it already:

```bash
docker --version
```

If that prints a version, go on to [Everyone: use Docker without sudo](#everyone-use-docker-without-sudo). If it says `command not found`, install it with [Docker's own steps](https://docs.docker.com/engine/install/ubuntu/):

**Fetch Docker's key.** Ubuntu uses it to check that what you install really comes from Docker:

```bash
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

**Tell Ubuntu where Docker's programs are.** This is one long command: copy it whole, and press `Enter` at the end.

```bash
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
```

**Install it.** Answer `Y` when it asks:

```bash
sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Go on to [Everyone: use Docker without sudo](#everyone-use-docker-without-sudo).

### If you use Debian

This is for Debian 12 and 13. Open a terminal.

**The tools.** The first line refreshes the list of programs, and the second installs three small ones. Does it say `sudo: command not found`, or that you're `not in the sudoers file`? [Fix that first](#if-something-doesnt-work).

```bash
sudo apt update
sudo apt install git python3-venv curl
```

**Docker** runs the practice servers. Maybe you have it already:

```bash
docker --version
```

If that prints a version, go on to [Everyone: use Docker without sudo](#everyone-use-docker-without-sudo). If it says `command not found`, install it with [Docker's own steps](https://docs.docker.com/engine/install/debian/):

**Fetch Docker's key.** Debian uses it to check that what you install really comes from Docker:

```bash
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

**Tell Debian where Docker's programs are.** This is one long command: copy it whole, and press `Enter` at the end.

```bash
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/debian
Suites: $(. /etc/os-release && echo "$VERSION_CODENAME")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF
```

**Install it.** Answer `Y` when it asks:

```bash
sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

Go on to [Everyone: use Docker without sudo](#everyone-use-docker-without-sudo).

### If you use Arch

Arch has everything in its own shop. **This also updates the rest of your system**, because Arch doesn't support installing new programs on an old system. Answer `Y` when it asks:

```bash
sudo pacman -Syu --needed git python curl docker docker-buildx docker-compose
```

Arch doesn't start a program just because you installed it. This starts Docker now, and each time the computer starts:

```bash
sudo systemctl enable --now docker.service
```

Does that fail? If the update brought a new Linux kernel, restart the computer and try again. Then go on to [Everyone: use Docker without sudo](#everyone-use-docker-without-sudo).

### If you use another Linux

Install Git, Python 3.10 or later (with `venv`), and `curl` with your system's own installer. Then choose your Linux on [Docker's page](https://docs.docker.com/engine/install/), and follow it. Fedora, for example, is there. Afterwards, start Docker:

```bash
sudo systemctl enable --now docker
```

### Everyone: use Docker without sudo

This puts you in the group of people who may:

```bash
sudo usermod -aG docker "$USER"
```

**Know what that does:** whoever is in the group `docker` can do anything on this computer. On your own laptop that's fine.

**Now log out and in again**, or it won't know about the group yet:

- **Linux:** log out of your computer, and in again.
- **Windows:** close the Ubuntu window, type `wsl --shutdown` in PowerShell, and open Ubuntu again.
- **Mac:** type `exit`, and then `multipass shell devops`.

See if it works:

```bash
docker run --rm hello-world
```

`Hello from Docker!` means you're ready.

### Everyone: get the course

This fetches it (less than 1 MB), unpacks it into a new folder `devops-from-zero`, and goes in:

```bash
curl -fL https://sagebeme.github.io/devops-from-zero/devops-from-zero.tar.gz | tar xz
cd devops-from-zero
```

Do it only once: unpacking it again in the same place puts empty files over your answers. For a newer version, use another folder.

Then:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

The first line makes a private place for the course's Python packages, and the second switches it on. **Type the second line again in every new terminal**, or `./lab test` won't find its tools.

### Everyone: try it

```bash
./lab start 1
./lab shell
```

**What that does:** `./lab start 1` makes a practice server, a small, separate Linux computer, and puts Day 1's files in it. `./lab shell` takes you in. The first start takes a few minutes. When the line in front of your cursor changes to `amina@web-01`, you're inside your first server. Type `exit` to come back. Now open [Day 1](phase-1-linux-and-the-shell/day-001-your-first-server/README.md).

## How a day works

```
phase-4-web-servers/day-032-open-for-business/
├── README.md      the brief, what you'll use, steps, a kata, and help when you're stuck
├── starter/       your files. The top of each one says what it should do
├── solution/      one way to do it, for when you've really tried
└── test_day.py    the tests
```

1. Read the brief. Then, **before you try any command**, make the day's servers: `./lab start 32`. `./lab shell` takes you in.
2. Read on, and try things out in there. The line starts with `amina@` when you're in a practice server, and with your own name when you're on your laptop. The shop's folders, like `/srv/duka`, are only in the server.
3. Write your answers in `starter/`, with any editor on your laptop. Inside the server the same folder is `/work`.
4. `./lab test 32` runs them in fresh servers, and says what's missing.
5. Do the **kata**, a small puzzle to finish with.
6. `./lab stop`.

**On Windows or a Mac:** your browser can't open a practice server's own address, the one `./lab status` shows. Use `curl` in your Ubuntu window for those. An address that starts with `http://localhost` does open in a browser on Windows. On a Mac, use `curl` there too, in a second Terminal with `multipass shell devops`. The tests don't need a browser.

Something's broken beyond repair? `./lab reset` gives you new servers. Your files in `starter/` stay.

Look into `solution/` after you've tried. Read it, close it, and write your own version from memory. That works far better than copying.

Do you want to ask an AI tool for help? You don't need one, and never a paid one. [Learning with AI tools](WORKING-WITH-AI.md) says how to use them so that you still learn, and how to check what they give you.

## If something doesn't work

- **`Docker isn't installed`**: go back to your own system in [Setting up](#setting-up).
- **`sudo: command not found`, or `not in the sudoers file`** (often on Debian): your user isn't an administrator yet. Type `su -` and the password of `root`, then `apt install sudo` and `usermod -aG sudo YOUR_NAME`. Log out and in again.
- **`permission denied ... docker.sock`**: you're not in the group `docker` yet. Did you [log out and in again](#everyone-use-docker-without-sudo)? `groups` shows the groups you're in.
- **`Cannot connect to the Docker daemon`**: Docker is installed but not running. `sudo systemctl start docker`. With Docker Desktop: open it first.
- **`conflicts`, while installing Docker**: an older Docker is in the way. Docker's page says how to remove it, on [Ubuntu](https://docs.docker.com/engine/install/ubuntu/#uninstall-old-versions) and on [Debian](https://docs.docker.com/engine/install/debian/#uninstall-old-versions).
- **`No module named pytest`**: `. .venv/bin/activate`
- **Is it me, or my laptop?** `./lab test 32 --solution` checks our answer. If that fails too, it's not you.
- **The disk is full**: `docker system df` shows what Docker uses.

## Undoing it

When you've finished, this removes the course's practice servers and their images from Docker, and nothing else. **Your answers stay**: they're in the course's folder.

```bash
./lab stop && ./kube stop
docker images --format '{{.Repository}}:{{.Tag}}' | grep -E '^(devops-lab-|duka-kube)' | xargs -r docker rmi
```

What you made and fetched yourself in Phases 7 and 8 stays. `docker images` lists it, and `docker rmi NAME` removes one.

To take back the right to use Docker without `sudo` (log out and in afterwards):

```bash
sudo gpasswd -d "$USER" docker
```

To remove Docker itself:

- **Ubuntu or Debian:** follow Docker's page for [Ubuntu](https://docs.docker.com/engine/install/ubuntu/#uninstall-docker-engine) or [Debian](https://docs.docker.com/engine/install/debian/#uninstall-docker-engine). **Careful:** it also shows how to delete everything Docker keeps, for every project on this computer.
- **Arch:** `sudo pacman -Rns docker docker-buildx docker-compose`
- **Windows or a Mac:** you can remove the whole Ubuntu. **Careful: everything in it goes too, also your answers.** Copy those out first. On Windows, in PowerShell: `wsl --unregister Ubuntu`. If you used that Ubuntu before this course, don't. On a Mac: `multipass delete --purge devops`

The course's folder is an ordinary folder: delete it when you no longer want your answers.

## The website

The same lessons, with a page for each day, a checklist, and a plan of the shop that grows with you:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open <http://localhost:8000/site/>. Your progress stays in your browser.

## Checking the course itself

`python3 tools/verify.py` proves for every day that the solutions pass, that the empty starters fail, and that the scripts are clean. `python3 tools/sitedata.py` writes the website's data and [SOURCES.md](SOURCES.md) again after a change. [CODING-RULES.md](CODING-RULES.md) says how scripts are written here.

Last checked: **23 December 2026**, with Ubuntu 26.04, Nginx 1.28, HAProxy 3.2, MySQL 8.4, Ansible 2.20, Prometheus 3.17, OpenTofu 1.13 and Kubernetes 1.37. Commands change with time. If one doesn't work any more, look at the date first, and then at the lesson's sources.

**What we couldn't test:** a real certificate from Let's Encrypt (Day 37), real servers from Hetzner (Day 57), the workflows running on GitHub itself (Days 62 and 63), and anything that needs a cloud account (Day 68). The lessons say so where it matters.

## Licence and thanks

The text and the code are free to use, change and share, if you say where they're from: [CC BY 4.0](LICENSE). The order of topics began with the ALX system engineering and DevOps projects. No text was taken from them. Where the facts come from is in [SOURCES.md](SOURCES.md).

Duka Letu, Soko Safi, their people and their customers are made up. So are all passwords in the lessons: they open nothing but the practice servers.
