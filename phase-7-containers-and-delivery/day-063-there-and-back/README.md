# Day 63: There and Back

## The brief

It's Friday, 16:55. The new version is live and the shop shows nothing but errors. How do you get yesterday's version back? If the answer begins with "let me see what I changed", you don't have a way back. Today, going back takes ten seconds and no thinking. After that, going forward stops being frightening.

## What you'll use

**Where:** on your laptop, with Docker. There's no practice server today: you start the containers yourself. This is your real Docker, so only stop or remove containers, images and volumes that you made for the course.

- **A version is a box that never changes.** `duka:1.4.0` is built once, tested, and deployed as it is. Never build another one under the same number, and never deploy `latest`: nobody can say what's in it, or what was in it yesterday.
- **Release and deploy are two things.** A *release* makes the box. A *deploy* puts it in service. Going back is just a deploy of an older box.
- **A deploy isn't finished when the command ends**, but when the new version says that it's well. `docker compose up -d --wait --wait-timeout 60` waits for the health check, and ends with an error if it doesn't come.
- **What about the data?** The box goes back, and the database doesn't. So change tables in small steps that the *old* version can live with too: first add the new column, a few versions later remove the old one.

In a company, the boxes are kept in a **registry**, a shelf for images. GitHub has one, `ghcr.io`. The robot builds the box and puts it on the shelf, and the server takes it from there:

```yaml
on:
  push:
    tags: ["v*"]
```

## Steps

In the folder: `shop/` (the box's recipe) and `compose.yaml`, which takes its version from `SHOP_VERSION`. Both given. Two more settings can come from outside, for the tests: `IMAGE` (default `duka`) and `PORT` (default 8080).

1. `release.sh VERSION`: build `IMAGE:VERSION` with `--build-arg VERSION=...`. Only versions like `1.4.0` (three numbers). If that version exists already, refuse.
2. `deploy.sh VERSION`: refuse a version that doesn't exist, without touching the shop. Otherwise start it and wait up to 60 seconds until it's healthy.
   - It's well: add the line `DATE VERSION ok` to `releases.log`.
   - It isn't: add `DATE VERSION failed`, start the last version that was `ok`, and end with 1.
3. `rollback.sh`: deploy the version that was `ok` before the present one.
4. `.github/workflows/release.yml`: on a tag `v*`, build the box and put it in `ghcr.io`. `contents: read`, `packages: write`, and nothing more. Use `docker/login-action@8aa5831fb8d48d8f76594c7ddde61ae58019f550 # v4.8.0` with `secrets.GITHUB_TOKEN`, and `docker/build-push-action@c3c9e263c25d99ce0380d002d59b67737d91b0dc # v7.4.0`. **Needs an account, and not tested here** beyond `actionlint`.
5. `./lab test 63`. It makes a version that never gets well, and looks at what your customers see.

## The kata: Tidy the Shelf

In `kata.sh`: remove old versions of `IMAGE`, and keep the three highest and the one in service (the last `ok` in `releases.log`). 1.10.0 is higher than 1.9.0: `sort -V` knows that.

## When you're stuck

- **`--wait` ends at once**: does the image have a `HEALTHCHECK`? Without one, "started" is enough for Compose.
- **Going back twice brings the bad version back**: "the one before" means the last `ok` with *another* number than the present one.
- **The shop is closed for a moment during a deploy**: with one container, yes. Two and a load balancer (Day 58) or Kubernetes (Day 67) solve that.
- **`set -e` ends your script before the rescue**: put the risky command in an `if`.

## Sources

- [Semantic Versioning](https://semver.org/)
- [Docker Compose: up](https://docs.docker.com/reference/cli/docker/compose/up/)
- [GitHub: publishing Docker images](https://docs.github.com/en/actions/tutorials/publish-packages/publish-docker-images)
- [Google SRE book: release engineering](https://sre.google/sre-book/release-engineering/)
