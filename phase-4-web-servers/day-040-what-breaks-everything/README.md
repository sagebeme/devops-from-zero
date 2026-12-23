# Day 40: What Breaks Everything?

## The brief

The owner asks a fair question: "If one of these machines dies on a Saturday, do we still sell?" You can't answer it from settings files. You answer it with a drawing: boxes for machines, arrows for who talks to whom, and a finger that covers one box at a time.

A part that takes the whole shop down when it fails is a **single point of failure**. Most outages you read about in the news are one of those.

## What you'll use

**Where:** on your laptop, in a text editor. There's no server today.

Drawings kept as text can live in Git, next to the settings, and change with them. **Mermaid** is a small language for that, and GitHub draws it for you:

```mermaid
flowchart LR
    visitor --> lb-01
    lb-01 --> web-01
    lb-01 --> web-02
    web-01 --> db-01
    web-02 --> db-01
```

Now cover one box at a time and ask: is there still a way from `visitor` to a database? Cover `web-01`: yes, through `web-02`. Cover `lb-01`: no.

- **Redundancy** means having a spare. It costs money, and the spare must be able to carry the full load *alone*. Two servers, each 70% busy, aren't redundant: when one dies, the other needs 140%.
- **Active-active**: all of them work all the time (web servers). **Active-passive**: one works, one waits (most databases, and pairs of load balancers).
- **The spare you never tested doesn't work.** Switch over on purpose, on a quiet Tuesday.
- The drawing doesn't show everything: two servers in the same building share a power cable. The same is true of one DNS account, one expired certificate, and one person who knows the password.

**Availability in numbers.** If a part works 99% of the time and you need all of a chain of them, multiply: two in a row give 0.99 × 0.99 = 98.01%. If you have two of them and need only one, multiply the *failures*: 0.01 × 0.01 = 0.0001, so 99.99%.

| Up | Down in a 30-day month |
|---|---|
| 99% | 7 hours 12 minutes |
| 99.9% | 43 minutes |
| 99.99% | 4 minutes |

## Steps

No servers today, just a text editor. `today.mmd` in this folder is the shop as it is.

1. `starter/spof.txt`: write the names of the single points of failure in `today.mmd`, one per line. (Not `visitor`. If your customer fails, that's another course.)
2. `starter/better.mmd`: draw the shop so that **no** single machine takes it down. Use the same style, with one arrow per line. Names start with what they are: `lb-`, `web-`, `db-`. At most 7 machines, because the owner is paying. A visitor may only reach a load balancer, and a load balancer only web servers.
3. `starter/why.md`: for each machine you added, one line: `NAME: what happens now when the other one fails`.
4. `./lab test 40`

To see your drawing, paste it at [mermaid.live](https://mermaid.live).

## The kata: The Sums

In `kata.txt`, as percentages with two decimal places:

```
three_in_a_row_at_99=
two_of_which_one_is_enough_at_95=
one_lb_at_99_then_two_webs_at_99=
```

## When you're stuck

- **The test says a machine is still a single point of failure**: cover it in your own drawing, and follow the arrows.
- **Two load balancers: how does a visitor pick?** With two addresses in DNS, or one address that moves from one to the other (a "floating IP", with a tool called keepalived).
- **Do both databases take orders?** Usually one does, and the other copies it and waits. Day 45 builds that.

## Sources

- [Mermaid: flowcharts](https://mermaid.js.org/syntax/flowchart.html)
- [Google SRE book: embracing risk](https://sre.google/sre-book/embracing-risk/)
