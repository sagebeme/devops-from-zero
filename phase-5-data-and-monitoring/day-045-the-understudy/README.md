# Day 45: The Understudy

## The brief

A nightly backup means that if `db-01` dies at 6pm, a whole day of orders dies with it. In a theatre, an **understudy** learns the leading role and stands behind the curtain every night. Today `db-02` becomes one: it copies every change from `db-01` within a moment, and can take over. This is **replication**.

## What you'll use

**Where:** in the practice servers, not on your laptop. Make them first with `./lab start 45`, and go in with `./lab shell db-02`. Not every command below works straight away: some names are only examples, and some things exist only after the Steps.

- The **source** writes every change into its **binary log**. The **replica** reads that log over the network and does the same.
- Each change gets a number that's unique in the world, a **GTID**. So a replica knows exactly what it has and what's missing.

```ini
[mysqld]
server_id = 1                       # different on every server!
gtid_mode = ON
enforce_gtid_consistency = ON
```

On the replica, also `super_read_only = ON`: nobody, not even root, can change data there by accident. Two databases that each took different orders can't be put back together.

```sql
-- on the source
CREATE USER 'copier'@'ADDRESS' IDENTIFIED BY '...' REQUIRE SSL;
GRANT REPLICATION SLAVE ON *.* TO 'copier'@'ADDRESS';
-- on the replica
CHANGE REPLICATION SOURCE TO SOURCE_HOST='...', SOURCE_USER='copier', SOURCE_PASSWORD='...',
  SOURCE_AUTO_POSITION=1, SOURCE_SSL=1;
START REPLICA;
SHOW REPLICA STATUS\G
```

(MySQL renamed these. Older guides say `MASTER` and `SLAVE`, and in MySQL 8.4 the old commands are gone. The privilege kept its old name.)

- In the status, `Replica_IO_Running` and `Replica_SQL_Running` must both be `Yes`. `Seconds_Behind_Source` is how far behind it is.
- **A replica starts from a full copy.** `mysqldump --set-gtid-purged=ON` writes in the dump which changes it already contains, so the replica continues from there.
- **Replication is not a backup.** Otieno's `DELETE` reaches the understudy in a fraction of a second. You need both.

## Steps

```bash
./lab start 45
./lab shell db-02
```

`db-01` has the shop's data. `db-02` is empty, and can reach `db-01` by SSH as Amina.

1. `source.cnf` and `replica.cnf`: the settings for each. Both also need `bind-address = 0.0.0.0`.
2. `1-make-source.sh`, on `db-01`: the replica's address is the first argument, the password is in `COPIER_PASSWORD`. Settings in place as `zz-replication.cnf`, restart, and the user `copier` with only what's needed.
3. `2-make-replica.sh`, on `db-02`: the source's address is the first argument, the same password. Settings in place, restart, load a full copy from `db-01` over SSH, and start replicating.
4. `3-is_it_copying.sh`, on `db-02`: print `ok` and end with 0 if both parts run and it's less than 10 seconds behind. Otherwise print `broken` and end with 1.
5. `./lab test 45`

For the copy: `ssh -o StrictHostKeyChecking=accept-new db-01 "sudo mysqldump ... --databases duka" | sudo mysql`. Right before it, on the replica, run `RESET BINARY LOGS AND GTIDS`, so it starts with a clean memory. And `super_read_only` stops the loading too, so switch it off for a moment: `SET GLOBAL super_read_only = OFF`.

## The kata: The Lead Is Ill

`db-01` is gone. In `kata.sh`, on `db-02`, make it the new main database: stop replicating, forget the old source (`RESET REPLICA ALL`), and allow changes, now *and* after a restart. (`SET PERSIST` survives a restart.) After that, `db-01` must never come back as a source by itself: rebuild it as the new replica.

## When you're stuck

- **`Replica_IO_Running: Connecting`**: it can't get in. The address, the password, or the firewall. `Last_IO_Error` tells you.
- **`source and replica have equal MySQL server ids`**: that's `server_id`. If it says **`UUIDs`**, one server was made by copying the other's disk. Stop MySQL there, delete `/var/lib/mysql/auto.cnf`, and start it: it makes a new identity.
- **`GTID_PURGED can only be set when GTID_EXECUTED is empty`**: you skipped the `RESET`.
- **`--super-read-only option so it cannot execute this statement`**: good. That's the lock you asked for.

## Sources

- [MySQL 8.4: replication with GTIDs](https://dev.mysql.com/doc/refman/8.4/en/replication-gtids-howto.html)
- [MySQL 8.4: CHANGE REPLICATION SOURCE TO](https://dev.mysql.com/doc/refman/8.4/en/change-replication-source-to.html)
- [MySQL 8.4: what's gone](https://dev.mysql.com/doc/refman/8.4/en/mysql-nutshell.html#mysql-nutshell-removals)
