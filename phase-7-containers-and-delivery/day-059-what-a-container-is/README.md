# Day 59: What a Container Is

## The brief

Every practice server you've broken in 58 days was a container. Each started in a second, thought it was a computer of its own, and was thrown away afterwards. Today you look behind the curtain. A container isn't a small computer. It's an **ordinary program with blinkers on**.

## What you'll use

**Where:** on your laptop, with Docker. There's no practice server today: you start the containers yourself. This is your real Docker, so only stop or remove containers, images and volumes that you made for the course.

Linux can start a program and limit three things:

| What | How it's called | Which means |
|---|---|---|
| what it **sees** | namespaces | its own process list, its own network, its own host name |
| what it **gets** | cgroups | so much memory, so much processor, and no more |
| which **files** it has | the image | a folder tree that isn't your laptop's |

An **image** is a packed folder tree with a note "start this program". A **container** is one running from it. Twenty containers can run from one image.

A **virtual machine**, on the other hand, runs a whole operating system of its own. It's heavier, and its walls are thicker. All containers share your laptop's kernel. That's why they're quick, and why a container running as root with too many rights is a danger.

```bash
docker run --rm alpine:3.23 echo hello           # start, print, gone (--rm)
docker run -d --name page nginx:1.30-alpine      # in the background
docker ps                                        # what's running? (-a: also the stopped ones)
docker logs page
docker exec page ps                              # look around inside. Nginx has number 1
docker top page                                  # the same programs, with their numbers on your laptop
docker stop page && docker rm page
```

- **`-p 127.0.0.1:8080:80`**: port 8080 of the laptop leads to port 80 inside. **Without `127.0.0.1` it's open to everyone in your café**, and Docker goes around `ufw` while doing it.
- **`-v FOLDER:/inside:ro`**: a folder of yours, visible inside, read-only.
- **A container's own files die with it.** What must stay goes in a **volume**, storage that Docker keeps: `-v notes:/data`.
- Limits: `--memory 64m`, `--pids-limit 50`, `--read-only`, `--network none`, `--user 1000:1000`, `--cap-drop ALL` (none of root's special powers).

## Steps

No lab today. You work on your laptop, with Docker. **Safe**, as long as the containers are yours. **Careful** with `docker system prune` and `docker volume rm`: they don't ask which project something belongs to.

1. `1-page.sh NAME PORT`: serve the folder `page/` (next to the script) with `nginx:1.30-alpine`, in the background, in a container called NAME: only this laptop can reach it, on PORT; the folder is read-only; at most 64 MB of memory.
2. `2-notes.sh VOLUME TEXT`: with `alpine:3.23`, add TEXT as a line to a file in the volume, and print the whole file. The container is gone afterwards, the notes aren't.
3. `3-locked.sh COMMAND ...`: run a command you don't trust in `alpine:3.23`: no network, can't write anywhere, user 1000, none of root's powers, 64 MB, at most 50 processes, gone afterwards.
4. Look: `docker top NAME` and then `ps aux | grep nginx` on your laptop. There it is, an ordinary program.
5. `./lab test 59`

## The kata: The Inspector

In `kata.sh`: the argument is a container's name. `docker inspect` knows everything about it, and `-f '{{.Config.User}}'` picks out one thing. Print one line for each risk that applies, in this order, and end with 1 if there's any:

- `runs as root`: no user is set, or it's `0` or `root`
- `no memory limit`: `.HostConfig.Memory` is 0
- `privileged`: `.HostConfig.Privileged` is true
- `holds the Docker socket`: `/var/run/docker.sock` is among its mounts (`.Mounts`). Whoever has that can do anything on your laptop.

## When you're stuck

- **`permission denied ... docker.sock`**: you aren't in the group `docker`. (Setting up, in the course's README.)
- **`Conflict. The container name is already in use`**: a stopped one still has it. `docker rm NAME`.
- **`port is already allocated`**: another program has it. Day 48, Kisumu.
- **The folder is empty inside**: `-v` needs the full path. `$(cd "$(dirname "$0")" && pwd)`.

## Sources

- [Docker: what is a container?](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/) and [docker run](https://docs.docker.com/reference/cli/docker/container/run/)
- [Docker: packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
- [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html) and [cgroups(7)](https://man7.org/linux/man-pages/man7/cgroups.7.html)
