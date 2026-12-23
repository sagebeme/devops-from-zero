# Day 60: Pack the Shop

## The brief

"It works on my machine" is the oldest excuse there is. Today the shop, its Python, and every library it needs go in one box, and that same box runs on Wanjiru's laptop, on the test server and in production. The recipe for the box is a **Dockerfile**.

## What you'll use

**Where:** on your laptop, with Docker. There's no practice server today: you start the containers yourself. This is your real Docker, so only stop or remove containers, images and volumes that you made for the course.

```dockerfile
FROM python:3.14-slim                   # start from this image
WORKDIR /app                            # work in this folder
COPY requirements.txt .                 # from your folder into the image
RUN pip install --no-cache-dir -r requirements.txt
COPY duka.py .
USER 10001                              # not root
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "duka:app"]
```

```bash
docker build -t duka:1.0 .
docker run --rm -p 127.0.0.1:8000:8000 duka:1.0
docker history duka:1.0                 # the layers, with their sizes
```

- **Each instruction makes a layer**, and Docker keeps them. If nothing changed up to a line, it's reused. So what changes rarely goes first: libraries before your own code. In the other order, each changed letter in `duka.py` installs everything again.
- **A layer never forgets.** `COPY secret.txt` and then `RUN rm secret.txt`: the secret is still in the image. **`.dockerignore`** lists what Docker mustn't even look at.
- **Not root.** Make a user (`useradd --system --no-create-home --uid 10001 duka`), and switch with `USER 10001`. Everything after that line runs as that user. By number, because names mean nothing outside the image, and Kubernetes (Phase 8) checks the number.
- **`CMD` with brackets** starts the program directly. Without brackets there's a shell in between, `docker stop` can't reach the program, waits 10 seconds, and kills it.
- **Exact versions**, in `requirements.txt` too. Otherwise the box you build in March isn't the one you built in January.
- **`HEALTHCHECK`** lets Docker ask how the program is, like HAProxy on Day 39.

**hadolint** is the ShellCheck for Dockerfiles: `docker run --rm -i hadolint/hadolint:v2.17.0-alpine hadolint - < Dockerfile`

## Steps

1. `Dockerfile`:
   - from `python:3.14-slim`, with the libraries in `requirements.txt`, and then `duka.py`
   - a build argument `VERSION` (default `dev`) that becomes the environment variable `APP_VERSION`: `docker build --build-arg VERSION=1.0 ...`
   - runs as a user `duka`, who owns a folder `/data`, with `DUKA_DATA=/data/duka.db`
   - gunicorn on `0.0.0.0:8000` with 4 threads
   - a health check that asks `/readyz` every 5 seconds. The image has no `curl`, but it has Python: `python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/readyz')"`
2. `.dockerignore`: `.env`, `.git`, `*.db` and `__pycache__`. The tests put a `.env` with a secret in the folder. It must not get in.
3. Does hadolint say nothing? Good.
4. `./lab test 60`

## The kata: Leave the Tools at Home

`kata/make.py` turns `kata/products.csv` into a web page. You need Python to make the page, and not to show it. In `kata/Dockerfile`, use two stages: the first, called `make`, from `python:3.14-slim`, runs the script. The second, from `nginx:1.30-alpine`, takes only the finished `index.html` with `COPY --from=make`. The image has no Python in it.

## When you're stuck

- **`COPY failed: file not found`**: the path counts from the folder at the end of `docker build`, and `.dockerignore` hides files too.
- **`unable to open database file`**: `/data` belongs to root. Make the folder *and* give it to `duka`, before `USER`.
- **It runs, and nobody reaches it**: gunicorn listens on `127.0.0.1` *inside* the container. It has to be `0.0.0.0` there. The `127.0.0.1` for safety goes in `-p`.
- **hadolint DL3042 / DL3008**: every rule has a page that explains it.

## Sources

- [Docker: building best practices](https://docs.docker.com/build/building/best-practices/) and the [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [hadolint](https://github.com/hadolint/hadolint)
