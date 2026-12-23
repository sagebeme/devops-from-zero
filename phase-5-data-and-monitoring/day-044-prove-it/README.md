# Day 44: Prove It

## The brief

At 16:40 Otieno opens a MySQL prompt to delete one test order. He types `DELETE FROM orders` and presses Enter before the `WHERE`. Every order is gone, and the shop is still open, taking new ones. Today's question isn't "do we have a backup?" but "can we bring the orders back, without losing the new ones?"

## What you'll use

**Where:** in the practice server, not on your laptop. Make it first with `./lab start 44`, and go in with `./lab shell`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

Copying MySQL's files while it runs gives you rubbish, because they change as you copy. **`mysqldump`** asks MySQL for its data and writes it as SQL:

```bash
sudo mysqldump --single-transaction --quick duka > duka.sql       # out
sudo mysql -e "CREATE DATABASE duka_check"
sudo mysql duka_check < duka.sql                                  # in
```

- **`--single-transaction`** takes the whole copy as of one moment, while the shop keeps selling.
- A finished dump ends with a line `-- Dump completed on ...`. If it isn't there, the dump was cut short.
- `mysqldump duka | gzip > x.gz` squeezes it. `set -o pipefail` (Day 16) matters here: without it, a failed dump with a happy `gzip` looks like success.
- **Restore next door first.** Load the backup in a *new* database, look at it, and only then decide. `mysql duka < old.sql` replaces today's tables with yesterday's.
- **A backup is proven only by restoring it.** So let a script do that, every week.

Two words for the conversation with the owner: **RPO**, how much work you can afford to lose (with a nightly backup, up to a day), and **RTO**, how long you can afford to be closed. MySQL's binary log can take you to the minute before a mistake. That's called point-in-time recovery, and it's in the sources.

## Steps

**Careful:** practising on a real database is how the brief happened. Lab only.

```bash
./lab start 44
./lab shell
sudo mysql duka -e "SELECT * FROM orders"
```

1. `backup-db.sh`: dump `duka` into `/var/backups/duka-db/duka-YYYY-MM-DD_HHMMSS.sql.gz`. Write to a `.part` name, check that it's complete, then rename it. The folder is readable by root only (`700`), because it holds all the customers' data: `install -d -m 700 FOLDER` makes a folder and sets that in one go. Print the path last. If the dump fails, leave no file.
2. `restore-db.sh`: arguments are a backup and a *new* database's name. Make the database and load it. If a database with that name exists already, refuse. If loading fails, remove the half-filled one.
3. `check-backup.sh`: the argument is a backup. Restore it as `duka_check`, print `TABLE ROWS` for `orders` and `products`, then drop `duka_check`, whatever happened. End with 1 if it couldn't be restored, or `products` is empty.
4. `./lab test 44`

All three run as root.

## The kata: 16:40

In `kata.sh`: the argument is a backup from before the accident. Bring back every order that's in the backup and missing from the live table, keep the orders that came in since, and change nothing else. SQL can copy between two databases:

```sql
INSERT INTO duka.orders SELECT * FROM duka_check.orders AS old
WHERE old.id NOT IN (SELECT id FROM (SELECT id FROM duka.orders) AS live);
```

## When you're stuck

- **`Access denied; you need the PROCESS privilege`**: you aren't root. (Or add `--no-tablespaces`.)
- **A failed dump leaves a tiny `.gz`**: `gzip` made it. Use the `.part` name and a `trap`.
- **`ERROR 1007: database exists`**: the last check didn't clean up. `trap ... EXIT`.
- **The kata says `Duplicate entry`**: you copied rows that are still there.

## Sources

- [MySQL 8.4: mysqldump](https://dev.mysql.com/doc/refman/8.4/en/mysqldump.html)
- [MySQL 8.4: point-in-time recovery](https://dev.mysql.com/doc/refman/8.4/en/point-in-time-recovery.html)
