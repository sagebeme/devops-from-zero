# Day 68: Rented by the Hour

## The brief

The owner has read that "everything's in the cloud now", and that it's free. It's neither magic nor free. The cloud is other people's computers, rented by the hour. What's really new is that a mistake no longer costs you a broken server, but a bill. Today you learn what's for rent, who's responsible for what, and how to never be surprised by an invoice.

**Needs an account, and not tested here:** everything about real clouds in this lesson. The exercises need no account and cost nothing. The prices in them are **invented**.

## What you'll use

**Where:** on your laptop. There's no server today, and you don't need a cloud account.

**What's for rent.** The names differ, the things don't:

| You know it as | AWS | Google Cloud | Azure |
|---|---|---|---|
| a server | EC2 instance | Compute Engine VM | Virtual Machine |
| a disk | EBS volume | Persistent Disk | Managed Disk |
| a folder for files, backups | S3 | Cloud Storage | Blob Storage |
| MySQL, looked after for you | RDS | Cloud SQL | Azure Database for MySQL |
| Kubernetes, looked after for you | EKS | GKE | AKS |
| who may do what | IAM | IAM | Entra ID, RBAC |

There are smaller companies too (Hetzner, DigitalOcean, and local ones), with simpler price lists. For a shop with two servers, that's often the better choice.

**A region** is a place, with several separate buildings called **zones**. Choose one near your customers, because distance costs time (Day 23), and check whether the law says where personal data may be. Two servers in *one* zone can fail together.

**Who's responsible?** The company looks after the building, the power, the disks and the network. **You** look after what you put on it: updates, firewall, passwords, backups. With a "looked after" service, they take over more. But never who may log in, and never your data.

**What costs money**, and surprises people:

- **It runs, so it costs.** Nobody asks whether you use it.
- **A stopped server** costs nothing by itself, but its disk goes on costing, and so does a reserved address.
- **Public IPv4 addresses.** AWS charges $0.005 an hour for each, used or not. That's about $3.60 a month.
- **Traffic going out.** In is mostly free. Out is counted by the gigabyte.
- **Copies nobody deletes**: old backups and snapshots.

**"Free".** On 23 December 2026 the rules were these. Read them again before you sign up, because they change:

- **AWS**: new customers get $100 in credit, and up to $100 more for trying certain services. The free plan ends after 6 months or when the credit is gone. Then the account is closed, unless you've changed to a paid plan.
- **Google Cloud**: $300 for 90 days. Besides that, one very small server (`e2-micro`) a month in certain US regions, without an end date.
- **Azure**: $200 for the first 30 days. Some services are free for 12 months, and after that they run on **and cost money**.

All three want a payment card.

**Before you rent anything:**

1. Turn on two-step login for the main account, and then don't work with that account. Make a user with fewer rights.
2. **Set a budget with alerts**, at 50, 80 and 100 percent. An alert is a message. It **stops nothing**, and it can come hours late.
3. Write down *when* you'll delete it. Then build it with OpenTofu, because `tofu destroy` forgets nothing (Day 56).
4. Never put an access key in Git. Robots search GitHub for them day and night, and rent a hundred servers on your bill.

## Steps

1. `answers.txt`: who's responsible? Write `me` or `them`.
2. `bill.sh PRICES PLAN`: what will it cost? `prices.csv` has `item,unit,kes` with the unit `hour`, or something that's paid once a month. `plan.csv` has `thing,item,amount,hours`. If the unit is `hour`, the cost is amount × hours × price. Otherwise it's amount × price. Print `COST THING` for each line, in whole shillings (rounded), the dearest first, and at the end `TOTAL total`. The total is the sum of the exact costs, rounded once.
3. Look at the result for `plan.csv`. Which line surprises you? A month has 730 hours. What would you save by running the test server only on workdays from 8 to 18?
4. `./lab test 68`

## The kata: Before the Invoice

In `kata.sh`: the first argument is a file with a line `YYYY-MM-DD KES` for each day so far this month, the second is your limit. If things go on like this, what will the whole month cost? Print `forecast N` (the average per day × the days in this month, rounded), and end with 1 if that's above the limit.

## When you're stuck

- **`awk` skips the first line** with `NR > 1`. Two files at once: `FNR == NR` is true only for the first one (Day 7 used `-F,`).
- **How many days has the month?** `date -d "2026-02-01 +1 month -1 day" +%d`.
- **Rounded sums don't add up**: add first, round afterwards.

## Sources

- [AWS: shared responsibility](https://aws.amazon.com/compliance/shared-responsibility-model/), [the free tier's plans](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans.html), [prices for public addresses](https://aws.amazon.com/vpc/pricing/), [what a stopped server still costs](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html), and [budgets](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)
- [Google Cloud: free program](https://docs.cloud.google.com/free/docs/free-cloud-features), and [budgets don't stop spending](https://docs.cloud.google.com/billing/docs/how-to/budgets)
- [Azure: free account](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account)
