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

You need a computer with **Linux**, 8 GB of memory, about 10 GB of free disk space, and an internet connection for the first start of each phase. The course is tested on Ubuntu, on an ordinary Intel/AMD laptop.

**On Windows:** install [WSL](https://learn.microsoft.com/en-us/windows/wsl/install) with Ubuntu, and do everything inside it. **On a Mac:** Docker Desktop should do. We haven't tested either.

**Before you start: what this changes on your computer.** This part is on your real laptop, not in a practice server. It:

- installs a few programs (`git`, `python3-venv`, `curl` and Docker), and adds Docker's address to the places Ubuntu gets programs from
- lets your user run Docker without a password, which is as powerful as being the administrator
- makes one folder, `devops-from-zero`, and lets Docker use up to about 10 GB of disk

It doesn't change or delete your own files. Is it a work computer? Ask first. [Undoing it](#undoing-it) is further down.

**1. The tools.** Open a terminal (on Ubuntu: `Ctrl`+`Alt`+`T`) and type these. The first refreshes Ubuntu's list of programs, and the second installs three small ones. `sudo` means "do this as the administrator": it asks for your password, and shows nothing while you type it. That's normal.

```bash
sudo apt update
sudo apt install git python3-venv curl
```

**2. Docker**, the program that runs the practice servers. Maybe you have it already:

```bash
docker --version
```

If that prints a version, go on to "Use Docker without `sudo`". If it says `command not found`, install it. These are [Docker's own steps for Ubuntu](https://docs.docker.com/engine/install/ubuntu/) 22.04 and later. For another Linux, choose yours [on Docker's page](https://docs.docker.com/engine/install/).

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

**Use Docker without `sudo`.** This puts you in the group of people who may:

```bash
sudo usermod -aG docker "$USER"
```

**Know what that does:** whoever is in the group `docker` can do anything on this computer. On your own laptop that's fine.

**Log out of your computer and in again**, or it won't know about the group yet. Then see if it works:

```bash
docker run --rm hello-world
```

`Hello from Docker!` means you're ready.

**3. The course.** This fetches it (less than 1 MB), unpacks it into a new folder `devops-from-zero`, and goes in:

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

**4. Try it:**

```bash
./lab start 1
./lab shell
```

**What that does:** `./lab start 1` makes a practice server, a small, separate Linux computer inside your laptop, and puts Day 1's files in it. `./lab shell` takes you in. The first start takes a few minutes. When the line in front of your cursor changes to `amina@web-01`, you're inside your first server. Type `exit` to come back. Now open [Day 1](phase-1-linux-and-the-shell/day-001-your-first-server/README.md).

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

Something's broken beyond repair? `./lab reset` gives you new servers. Your files in `starter/` stay.

Look into `solution/` after you've tried. Read it, close it, and write your own version from memory. That works far better than copying.

## If something doesn't work

- **`Docker isn't installed`**: step 2 of "Setting up".
- **`permission denied ... docker.sock`**: you're not in the group `docker` yet. Did you log out and in again? `groups` shows the groups you're in.
- **`Cannot connect to the Docker daemon`**: Docker is installed but not running. `sudo systemctl start docker`
- **`conflicts`, while installing Docker**: an older Docker is in the way. Docker's page says [how to remove it](https://docs.docker.com/engine/install/ubuntu/#uninstall-old-versions).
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

To remove Docker itself, follow [Docker's page](https://docs.docker.com/engine/install/ubuntu/#uninstall-docker-engine). **Careful:** that page also shows how to delete everything Docker keeps, for every project on this computer. And the course's folder is an ordinary folder: delete it when you no longer want your answers.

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
