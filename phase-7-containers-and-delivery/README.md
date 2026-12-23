# Phase 7: Containers and delivery

The same shop, packed in boxes. And changes that test themselves and go live by themselves.

**You learn:** containers, Dockerfiles, Compose, tests, CI, deploys and going back.

**It ends with:** push your code, and the shop updates itself.

## The days

| Day | The job | What it teaches |
|---|---|---|
| 59 | [What a Container Is](day-059-what-a-container-is/README.md) | what a container really is, ports, volumes |
| 60 | [Pack the Shop](day-060-pack-the-shop/README.md) | a small, safe Dockerfile, not run as root |
| 61 | [The Whole Shop in One File](day-061-the-whole-shop-in-one-file/README.md) | the whole shop with Docker Compose |
| 62 | [A Robot That Checks](day-062-a-robot-that-checks/README.md) | tests, and GitHub Actions that run them |
| 63 | [There and Back](day-063-there-and-back/README.md) | versions, deploying, and undoing a deploy |
| 64 | [Project: Push, and It's Live](day-064-project-push-and-it-is-live/README.md) | `git push`, checked and switched over |

## Working on it

```bash
./lab test 59       # check your work
./lab test 59 --solution   # check ours, if you wonder whether your laptop is the problem
```

These days use your laptop's own Docker, not a practice server. The tests give everything they make a name that starts with `dt-`, and remove it afterwards. The parts on GitHub itself need a free account, and are marked **Not tested**.

How a day works, and how to set up your laptop, is in the [main README](../README.md).

## More to read

- [Docker: get started](https://docs.docker.com/get-started/): the official workshop.
- [The Twelve-Factor App](https://12factor.net/): twelve habits that make a program easy to run.
