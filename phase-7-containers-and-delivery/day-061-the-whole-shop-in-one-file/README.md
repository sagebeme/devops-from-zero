# Day 61: The Whole Shop in One File

## The brief

A new colleague starts on Monday. To run the shop on her laptop she needs a database, the program and Nginx, with the right settings, in the right order. The instructions are two pages long and out of date. Today the instructions become a file the computer can follow: `docker compose up`.

## What you'll use

**Where:** on your laptop, with Docker. There's no practice server today: you start the containers yourself. This is your real Docker, so only stop or remove containers, images and volumes that you made for the course.

**Docker Compose** starts several containers that belong together, from one `compose.yaml`:

```yaml
services:
  shop:
    build: ./shop                     # make the image from this folder...
    environment:
      DUKA_DB_HOST: db                # ...the other service's name is its address
    depends_on:
      db:
        condition: service_healthy    # wait until the database is really ready
    networks: [front, back]
  db:
    image: mysql:8.4                  # ...or take a finished one
    volumes:
      - data:/var/lib/mysql
    networks: [back]
volumes:
  data:
networks:
  front:
  back:
    internal: true                    # no way out to the internet, and none in
```

```bash
docker compose up -d --build --wait    # start everything, and wait until it's healthy
docker compose ps
docker compose logs -f shop
docker compose exec db bash
docker compose down                    # stop and remove. The volume stays
docker compose down -v                 # Careful: the volume, with all the orders, goes too
```

- **"Started" isn't "ready".** MySQL's container starts in a moment and MySQL itself needs 20 seconds. A health check plus `condition: service_healthy` bridges the gap.
- **Networks are walls.** The door is in `front`, the database in `back`, the shop in both. So Nginx can't reach the database, and neither can someone who breaks into Nginx.
- **Publish only the door.** `ports:` belongs on Nginx alone. The services reach each other without it.
- **Secrets** come from `.env` beside the file: `${DB_PASSWORD:?set it in .env}` stops with that message if it's missing. `.env` stays out of Git, and `.env.example` shows what's needed.

## Steps

The shop's image is yesterday's (`shop/`). `door.conf` (Nginx), `schema.sql` and `.env.example` are given.

1. Copy `.env.example` to `.env` and put in two passwords from `openssl rand -hex 16`.
2. `users.sh`: the MySQL image runs what's in `/docker-entrypoint-initdb.d/` **once**, when the volume is still empty, in alphabetical order. This script makes the user `duka` with `DB_PASSWORD`, who may read `products`, and read and add `orders`, and no more. Inside, `mysql -uroot -p"$MYSQL_ROOT_PASSWORD"` gets you in.
3. `compose.yaml`:
   - `db`: `mysql:8.4`, with `MYSQL_ROOT_PASSWORD`, `MYSQL_DATABASE: duka` and `DB_PASSWORD`; the volume; `schema.sql` as `10-schema.sql` and `users.sh` as `20-users.sh`, read-only; a health check: `mysql -h 127.0.0.1 -uduka -p"$$DB_PASSWORD" duka -e "SELECT 1"` (`$$` keeps Compose from filling it in, so the container does; and asking as `duka` proves that the users are there too)
   - `shop`: built from `./shop`, with the settings for MySQL, after `db` is healthy
   - `door`: `nginx:1.30-alpine` with `door.conf`, after `shop` is healthy, on `127.0.0.1:${PORT:-8080}`
   - all three `restart: unless-stopped`
4. `docker compose up -d --build --wait`, then open <http://localhost:8080>. (On a Mac, [use `curl` instead](../../README.md#how-a-day-works).)
5. `docker compose down`, up again. Are the orders still there?
6. `./lab test 61`

## The kata: Take the Orders Home

In `kata.sh`: the argument is a file name. Write a dump of the database `duka` there with `mysqldump` *inside* the container: `docker compose exec -T db ...`. (`-T`: no terminal, because the output goes to a file.) The password isn't in the script: the container knows it. Check that the last line says `Dump completed`. If not, remove the file and end with 1.

## One program, or many?

Three containers, and Compose calls each one a service. So are these "microservices"? No. Here are two words you'll hear at work:

- A **monolith** is one program that does everything.
- **Microservices** are several small programs, each with its own job, that talk to each other over a network. Each can be deployed without the others.

Count the programs somebody wrote for this shop: one, `duka.py`. It makes the page, lists the products and takes the orders. MySQL and Nginx stand beside it as helpers. So the shop is a monolith in a container, and that's no insult.

**What splitting costs you**, who has to run it:

- **Calls can fail.** Inside one program, one part simply asks another. Over a network the answer can be late, or never come, and every program needs a plan for that.
- **One transaction no longer covers everything.** A transaction is a group of changes that a database saves together, or not at all. If each program has its own database, one can save its half while the other fails.
- **There's more of everything**: more to deploy, watch, back up and secure, and more logs to search at night.

| Stay with one program when... | Split a part off when... |
|---|---|
| the team is small, or just starting | several teams keep waiting for each other |
| you're still finding out what the app should do | one part needs far more computers than the rest |
| money or stock must be saved together, or not at all | one part must keep working when another breaks |

Three cases from this shop:

- **Orders apart from products? A mistake.** For each order, `duka.py` looks up the price, and the database refuses an order for a product that doesn't exist (`FOREIGN KEY` in `schema.sql`). Split them, each with its own database, and that check is gone. When the products program is down, nobody can order.
- **More visitors? Not a reason yet.** Run a second copy of the whole program behind a load balancer, as on Day 38. Two copies of one program are still a monolith.
- **A text message to each customer?** The shop doesn't send any today. If it did, a small separate program could make sense: when the phone company is slow, the shop still takes orders, and the messages go out later.

**The rule of thumb:** start with one tidy program. Split off a part only when you can name the problem it solves.

## When you're stuck

- **You changed `users.sh`, and nothing happens**: the volume isn't empty any more, so it doesn't run. For practice data: `down -v`.
- **`dependency failed to start: container ... is unhealthy`**: `docker compose logs db`.
- **`host not found in upstream "shop"`**: Nginx started before the shop had an address. That's what `depends_on` is for.
- **`exec format error` or `bad interpreter`** in `users.sh`: Windows line endings, or no first line.

## Sources

- [Docker Compose: the file](https://docs.docker.com/reference/compose-file/) and [startup order](https://docs.docker.com/compose/how-tos/startup-order/)
- [The MySQL image](https://hub.docker.com/_/mysql)
- [James Lewis and Martin Fowler: Microservices](https://martinfowler.com/articles/microservices.html) and [Martin Fowler: Monolith First](https://martinfowler.com/bliki/MonolithFirst.html)
- [Microsoft: microservices, what they give and what they cost](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices)
