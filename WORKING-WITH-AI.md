# Learning with AI tools

An AI chat app can write most of the scripts in this course in seconds. That makes it a good tutor and a bad stand-in: when a server is down at night, you need to know what a command does before you press `Enter`. You don't need any AI tool for this course, and you never need to pay for one.

**The short version:** try first, ask for hints, never paste secrets, never give it a login to a real server, and never run what you can't explain.

## Why try by yourself first

Anthropic, the company that makes Claude, [tested this](https://www.anthropic.com/research/AI-assistance-coding-skills). 52 mostly junior developers did a small job with a Python library that was new to them. One group could use an AI assistant, and the other couldn't. In a quiz straight afterwards, the AI group got 50% on average, and the group that worked by hand 67%. The biggest gap was in finding out why something is broken, and that's most of this job.

How people used the AI mattered too. Those who let it do the work got less than 40% on average. Those who asked for explanations got 65% or more.

Don't read too much into it. It was one small study of one library, the quiz came minutes later, and it wasn't about servers. It also can't prove that asking for explanations *causes* better scores: perhaps those people were different to begin with.

So give each step a real try, say 15 minutes. Read the error, then the day's "When you're stuck". Ask the server itself: `man ufw` and `ufw --help` are free, work without internet, and describe the version you have (Day 3). Then ask an AI.

## Good questions, and ones that cheat you

| Ask this | Because |
|---|---|
| "Explain this log line in plain words. Don't fix anything: `connect() failed (111: Connection refused) while connecting to upstream`" | you learn to read logs |
| "What does each part of `find /srv -type f -perm -o=r` do?" | then check it in `man find` |
| "Here's my script and its error. Give me one hint, not the answer." | the last step stays yours |
| "What could go wrong if I run this twice?" | that's rule 4 in [How we write things](CODING-RULES.md) |
| "Quiz me on file permissions, one question at a time. Wait for my answer." | remembering is what makes it stick |

These feel quick, but teach you little:

- "Write `harden.sh` for me", before you've tried.
- Pasting every error, and running every fix, until the tests pass.
- "Is this right?" `./lab test N` tries it on a real server. A chat app can only give an opinion.

Did you take an answer from an AI after all? Treat it like `solution/`: read it, close it, and write your own from memory.

## The tools

Plans change, so there are no prices or limits here: follow the links. Checked on 29 December 2026.

| Tool | What it is | Free or paid |
|---|---|---|
| A chat app, such as [Claude](https://claude.ai) or [ChatGPT](https://chatgpt.com) | You type questions. It sees only what you give it. | Both have a free version. That's enough for this course |
| [Claude Code](https://code.claude.com/docs/en/setup) | Reads and changes files and runs commands on your computer | Paid: a paid Claude plan, or a Console account |
| [Codex](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) | The same kind of tool, from OpenAI | Included with free ChatGPT, says that page. The [pricing page](https://learn.chatgpt.com/docs/pricing) lists only the desktop app under Free |
| [GitHub Copilot](https://docs.github.com/en/copilot/get-started/plans) | GitHub's assistant | A limited free version, and a free plan for verified students |
| [OpenCode](https://opencode.ai/docs/) | An open source tool of the same kind. You choose the AI model it talks to | The tool is free. The model may not be |

Claude Code has a [Learning style](https://code.claude.com/docs/en/output-styles) that leaves small pieces for you to write: `/output-style learning`.

**The instruction file.** Coding tools look for a file with instructions. Ours is [AGENTS.md](AGENTS.md), and `CLAUDE.md` points Claude Code to it. It asks the tool to be your tutor: hints first, and no looking in `solution/`. **It's a request, not a lock**, and the tool may not always follow it. If it starts writing your answer, stop it and say "one hint only". A chat app doesn't see the file, so tell it yourself: "Be my tutor. One hint at a time, and don't write the answer."

## What never to paste

What you paste goes to another company's computers. So never paste:

- passwords, tokens and `.env` files
- private SSH keys (`~/.ssh/id_ed25519`; only the `.pub` half may be shared), cloud keys, and kubeconfigs, the files that let you into a Kubernetes cluster
- logs and settings that have any of those in them, or people's names, phone numbers or addresses

Blank them out first. This prints a copy with the secrets and the IPv4 addresses hidden, and doesn't change the file:

```bash
sed -E 's/(PASSWORD|TOKEN|SECRET|KEY)=.*/\1=HIDDEN/; s/([0-9]{1,3}\.){3}[0-9]{1,3}/ADDRESS/g' app.env
```

**Then read what's left before you paste it.** This finds only secrets written like `DB_PASSWORD=...`, not `password: ...`. Did one get out? Change it straight away. Deleting the chat isn't enough.

## Never give it a login to a real server

It suggests, you read, you run. No password, no SSH key, no "just connect and fix it". One wrong command there closes the shop.

Try it in a practice server first (`./lab start N`). If it goes wrong, `./lab reset` gives you a new one.

**A coding tool works on your laptop, not in the practice server.** It can do what you can do, and with Docker that's [nearly everything](README.md#everyone-use-docker-without-sudo). So read each command before you say yes. If your laptop has keys to real servers, use a chat app instead.

## Checking what it gives you

An answer can look tidy, sound sure, and be wrong. Before you run any of it:

1. **Read every command, and say what each part does.** Look up what you don't know in `man`.
2. **Look twice at the dangerous ones:** `sudo`, `rm`, `chmod 777`, `curl ... | bash` (it runs a stranger's script unread), anything that turns a check off (`--force`, curl's `-k`, `StrictHostKeyChecking=no`), and anything that touches SSH or the firewall.
3. **Know how to undo it** before you do it: a copy of the file, a second window that's still logged in.
4. **Check that it exists.** AI tools sometimes [make up packages](https://arxiv.org/abs/2406.10279), and options too. `man` knows the options, and `apt show NAME` knows the packages.
5. **Keep it small.** One change, then look. Not forty lines at once.
6. **Can't explain it? Don't run it.** Ask about that part, or do it a simpler way.

[Day 69](phase-8-kubernetes-and-the-cloud/day-069-look-at-it-like-a-thief/README.md#check-an-ais-script) has an exercise in exactly this.

## Sources

Opened on 29 December 2026:

- Anthropic: [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills)
- Claude Code: [setup](https://code.claude.com/docs/en/setup), [instruction files](https://code.claude.com/docs/en/memory), [output styles](https://code.claude.com/docs/en/output-styles)
- OpenAI: [Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan), [pricing](https://learn.chatgpt.com/docs/pricing), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- GitHub: [Copilot plans](https://docs.github.com/en/copilot/get-started/plans), [custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- OpenCode: [introduction](https://opencode.ai/docs/), [instructions](https://opencode.ai/docs/instructions/)
- Spracklen and others: [We Have a Package for You!](https://arxiv.org/abs/2406.10279), on made-up package names

**Not tested:** how each tool behaves with this course. We only read what these pages say.
