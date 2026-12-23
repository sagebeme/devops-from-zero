# Day 43: One List of Orders

## The brief

On Day 42 each web server kept its own orders, so the owner saw a different number on every click. Today both get one shared memory: a **database server**, a program that stores data in tables and answers questions about it, on its own machine. Everything the shop is worth will be in there. So the lesson is only half about MySQL. The other half is who may touch it.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 43`, and go in with `./lab shell db-01`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

You talk to MySQL in **SQL**. You need only a little of it to run a database:

```sql
CREATE DATABASE duka;
CREATE USER 'duka'@'172.20.0.3' IDENTIFIED BY 'long-random-password';
GRANT SELECT, INSERT ON duka.orders TO 'duka'@'172.20.0.3';
SHOW GRANTS FOR 'duka'@'172.20.0.3';
SELECT COUNT(*) FROM duka.orders;
```

```bash
sudo mysql                          # on the database server: root gets in through sudo, with no password
sudo mysql duka -e "SOURCE /shop/schema.sql"     # run a file of SQL inside the database duka
sudo mysql -e "SHOW DATABASES"      # one line
```

- **A MySQL user is a name *and* a place.** `'duka'@'172.20.0.3'` can only log in from that address.
- **Least privilege.** The shop reads products, and reads and adds orders. So that's all its user may do: `SELECT` (read) and `INSERT` (add). It can't change a price, delete an order, or drop a table. If someone breaks into the app, they can't either. (Never give an app `ALL PRIVILEGES`.)
- **MySQL's settings** are in `/etc/mysql/mysql.conf.d/`. The last file in alphabetical order wins (the opposite of SSH on Day 28). Digits come before letters, so `99-duka.cnf` would *lose* to Ubuntu's own `mysqld.cnf`. Hence the name `zz-duka.cnf`. Two matter today:

```ini
[mysqld]
bind-address = 0.0.0.0
require_secure_transport = ON
```

  Out of the box, MySQL answers only its own machine. The first line opens it to the network, so **the firewall goes on first**. The second refuses anyone who doesn't use encryption.

- **Make passwords, don't invent them:** `openssl rand -hex 16`.

## Steps

```bash
./lab start 43
./lab shell db-01
```

`db-01` has MySQL, not started. `web-01` has the shop as a service that reads `/etc/duka/duka.env`. The tables are in `/shop/schema.sql`.

1. `0-duka.cnf`: the two settings above.
2. `1-setup-db.sh`, on `db-01`. The first argument is the web server's address, and the password is in the environment variable `DUKA_DB_PASSWORD`:
   - the firewall: SSH from anywhere, 3306 only from the web server, the rest refused
   - the settings in place as `/etc/mysql/mysql.conf.d/zz-duka.cnf`; MySQL restarted, and on at every start-up
   - the database, the tables, and the user `duka` for that address, with **only** `SELECT` on `products`, and `SELECT` and `INSERT` on `orders`
   - safe to run twice
3. `2-connect.sh`, on `web-01`. The first argument is the database server's address, the password comes the same way. Write `/etc/duka/duka.env` (mode `600`) with `DUKA_DB_HOST`, `DUKA_DB_USER`, `DUKA_DB_PASSWORD` and `DUKA_DB_NAME`, and restart `duka`.
4. `./lab test 43`

## The kata: Read-Only Rehema

Rehema, the accountant, wants to query orders herself. In `kata.sql`, make a user `rehema`, who logs in on the database server only (`'rehema'@'localhost'`) with `IDENTIFIED WITH auth_socket`, which means "whoever Linux says is rehema, no password". She may read both tables and change nothing. Running it twice mustn't fail.

## When you're stuck

- **`ERROR 1045 Access denied for user 'duka'@'...'`**: read the address in the message. That's where MySQL thinks you come from. It must match the user's place exactly.
- **`Can't connect to MySQL server (110)`** is a time-out: the firewall. **`(111)`** is refused: MySQL isn't running, or listens only on `127.0.0.1`. `sudo mysql -e "SELECT @@bind_address"` shows which setting won.
- **`Connections using insecure transport are prohibited`**: the client isn't using encryption, and `require_secure_transport` is doing its job.
- **`CREATE USER` fails the second time**: `CREATE USER IF NOT EXISTS`. The old password stays then, so follow it with `ALTER USER ... IDENTIFIED BY ...`.

## Sources

- [MySQL 8.4: access control](https://dev.mysql.com/doc/refman/8.4/en/access-control.html) and [GRANT](https://dev.mysql.com/doc/refman/8.4/en/grant.html)
- [MySQL 8.4: encrypted connections](https://dev.mysql.com/doc/refman/8.4/en/using-encrypted-connections.html)
