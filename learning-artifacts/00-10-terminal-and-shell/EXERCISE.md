# Exercise: Terminal & Shell (Phase 0, Lesson 10)

A hands-on workbook for [the lesson](../../phases/00-setup-and-tooling/10-terminal-and-shell/docs/en.md), adapted for **Windows 11 + Git Bash**, with WSL Ubuntu for the `tmux` part.

**Progress:** Mission 1 done (2026-11-24). Missions 3 and 4 done (2026-11-26). Mission 5, the Mission 6 macOS walkthrough, and Missions 7–9 done (2026-11-29). The lesson quiz scored 2/3. **Review:** SSH local port forwarding. **Next lesson:** Linux for AI. The Mission 6 NVIDIA exercise is still available on Windows. Mission 2 completion is not recorded here.

**Latest session:** On macOS with zsh, use `python3`. From the repository root, the exercise folder is `learning-artifacts/00-10-terminal-and-shell`. Adapt the Windows commands below for the current machine.

**Mission 3 checkpoint (2026-11-26):** Completed challenges 3a–3e interactively. Learner reported 100 loss lines, 20 warnings, a 100-line `losses.txt`, the lowest loss at epoch 100 (`0.3432`), the five highest warning percentages in descending order, and the 10 requested epoch lines. Confirmed `grep -i "error"` finds the uppercase error at epoch 50. Reviewed that `awk` prints to stdout, which can be redirected to a file; shell backticks perform command substitution; regex alternatives mean OR; and `grep -c` counts matching lines rather than individual occurrences. After explanation, correctly counted two matching lines in a three-line example.

**Mission 4 checkpoint (2026-11-26):** Started the simulated training in the background, watched its log with `tail -f`, and confirmed `Ctrl+C` stopped the watcher while training continued. Suspended and resumed training with `fg`, `Ctrl+Z`, and `bg`. Filtered live warnings, then stopped practice runs by job number and by PID. Chose `tmux` for reconnecting to the same terminal session. Revisit `grep --line-buffered` if needed. It changes when matches are written and leaves their text intact.

**Mission 5 checkpoint (2026-11-29):** Used `tmux` on macOS to create a session with three panes and watch simulated training with `tail -f`. Reported that training kept running while detached. Correctly answered that `&` alone does not guarantee a job survives closing a regular terminal.

**Mission 6 checkpoint (2026-11-29):** Identified 19 GPU cores with `system_profiler` on the Apple M2 Pro Mac. Discussed the 16 GB of unified memory and how Activity Monitor’s GPU History can show activity from drawing windows. Correctly picked the utilization percentage in a sample CSV row. The live graph was explained, and the Windows `nvidia-smi` commands remain to try.

**Mission 7 checkpoint (2026-11-29):** Defined `labls` in zsh, checked that a new tab did not know it, then loaded it with `source ./my_aliases.sh`. Ran `lowest train.log` and found epoch 100 at loss `0.3432`. Reviewed `$1` as the first function argument and `~/.zshrc` as the place to load shortcuts automatically. Identified `tls` for listing `tmux` sessions and `gpumem` as dependent on NVIDIA tooling.

**Mission 8 checkpoint (2026-11-29):** Used `ssh -G -F ./ssh-practice.conf gpu` to preview `localhost`, user `practice`, and port `22`. Reviewed how `scp` specifies a remote destination with `host:path`. An attempted copy reached `localhost:22` and the connection was refused. Discussed SSH local port forwarding for opening a remote Jupyter service at `http://localhost:8888` in the local browser.

**Mission 9 checkpoint (2026-11-29):** Compared two simulated runs on macOS. Correctly predicted that the `0.01` run would cross loss `1.0` first, then found epoch 5 for that run and epoch 48 for the `0.001` run. Compared accuracy, built a warning count over `*.log`, and checked the files using the most disk space. See [capstone commands and results](my-answers.md).

**Lesson quiz (2026-11-29):** Scored 2/3. Correctly identified the benefit of reattaching to a `tmux` session and the effect of `> output.log 2>&1`. Skipped the question about using `ssh -L` to access a remote Jupyter server. Review how the local port and the remote destination fit into that command.

**How to use it:** do one mission at a time. Each mission has three parts:

1. **Predict:** write down what you think will happen *before* you run anything.
2. **Run:** type the commands yourself. Don't copy and paste them, because typing is how they stick.
3. **Check:** answer the questions. Write your answers in `my-answers.md` in this folder.

You'll use a fake training script, `make_fake_log.py`, as practice material. It prints training progress to **stdout** and warnings/errors to **stderr**, like a real training run.

### Which terminal to use

| Missions | Terminal |
|---|---|
| 1–4, 6–9 | **Git Bash** (VS Code: Terminal → New Terminal → pick "Git Bash" from the `+ ▾` menu) |
| 5 (tmux) | **WSL Ubuntu** (type `wsl` in Git Bash or PowerShell) |

On this machine, Python is `py`, not `python3`.

---

## Mission 1: Know where you are

**Concepts:** shell vs terminal, the working directory, paths, keyboard shortcuts.

The *terminal* is the window. The *shell* is the program inside it that reads what you type and runs it. Git Bash runs `bash`. PowerShell is a different shell with a different language.

**Predict:** What will `pwd` print right after you open Git Bash? Will it look like `D:\...` or something else?

**Run:**

```bash
echo $SHELL
pwd
cd /d/ai-engineering-from-scratch/learning-artifacts/00-10-terminal-and-shell
pwd
ls
ls -la
cd ..
pwd
cd -
cd ~
pwd
cd -
```

Then practise these keys:

| Key | Does |
|---|---|
| `Tab` | Autocomplete a file or folder name. Type `cd /d/ai-eng` then press Tab |
| `↑` / `↓` | Step through previous commands |
| `Ctrl+R` | Search your history. Press it, type `ls -la`, and press Enter |
| `Ctrl+L` | Clear the screen (same as `clear`) |
| `Ctrl+C` | Cancel the running command. Try it on `sleep 30` |

**Check:**

- 1a. How does Git Bash write the Windows path `D:\ai-engineering-from-scratch`?
- 1b. What do `~`, `..`, `.` and `cd -` each mean?
- 1c. `ls -la` shows entries that plain `ls` doesn't. Which ones, and why are they hidden?

---

## Mission 2: Redirects: where does output go?

**Concepts:** stdout vs stderr, `>`, `>>`, `2>`, `2>&1`, `tee`.

Every program has two output streams. **stdout** (stream 1) carries normal output, and **stderr** (stream 2) carries errors and warnings. Both appear on your screen by default, but you can send them to different places.

**Predict:** If you run `py make_fake_log.py > run.log`, will you still see anything on screen? If yes, what?

**Run, one line at a time, and look at the result after each:**

```bash
py make_fake_log.py
py make_fake_log.py > run.log
cat run.log | head
py make_fake_log.py > out.log 2> err.log
cat err.log
py make_fake_log.py > all.log 2>&1
py make_fake_log.py --seed 1 >> all.log 2>&1
wc -l run.log all.log
py make_fake_log.py --epochs 5 2>&1 | tee teed.log
```

**Check:**

- 2a. In the first `> run.log` run, what still appeared on screen, and why?
- 2b. Why is `all.log` longer than `run.log`? (Use `wc -l` to back up your answer.)
- 2c. What's the difference between `>` and `>>`? What would you lose by using the wrong one?
- 2d. What does `tee` give you that `>` doesn't?

---

## Mission 3: Pipes: ask questions of a log

**Concepts:** `|`, `grep`, `wc -l`, `head`, `tail`, `awk`, `sort`, `uniq`.

A pipe `|` feeds one command's stdout into the next command's stdin. Small tools chained together answer big questions. Think of it as a Grasshopper definition with one wire per step.

First, make a log to study:

```bash
py make_fake_log.py --epochs 100 > train.log 2>&1
head -3 train.log
tail -3 train.log
```

**Predict:** `grep "loss" train.log | wc -l`: what number will it print, and why that number?

**Run and figure out what each part does:**

```bash
grep "loss" train.log | wc -l
grep "WARNING" train.log | wc -l
grep -c "WARNING" train.log
grep -i "error" train.log
grep "loss" train.log | awk '{print $4}' | head
grep "loss" train.log | awk '{print $NF}' | head
grep "loss" train.log | sort -k4 -n | head -3
```

`awk '{print $4}'` prints the 4th space-separated word on each line. `$NF` is the *last* word.

**Challenges (build each pipeline yourself):**

- 3a. Save only the loss values (one number per line) to `losses.txt`. It must have exactly 100 lines.
- 3b. Which epoch had the **lowest** loss? Use one pipeline.
- 3c. Print the 5 lines with the highest GPU memory percentage from the warnings.
- 3d. Show the loss at epochs 10, 20, …, 100 only. (Hint: `grep -E "epoch (10|20|30)/"`, then extend the list.)
- 3e. Why does `grep "loss" train.log | wc -l` give the same number as `grep -c "loss" train.log`?

---

## Mission 4: Background jobs and live logs

**Concepts:** `&`, `jobs`, `fg`, `Ctrl+Z`, `kill`, `tail -f`, `nohup`, PIDs.

A real training run takes hours. You need your terminal back while it runs.

**Predict:** After you run a command with `&` at the end, can you type new commands straight away? Where does its output go?

**Run:**

```bash
py make_fake_log.py --epochs 60 --delay 1 > live.log 2>&1 &
jobs
tail -f live.log
```

Press `Ctrl+C` to stop *watching*. Then:

```bash
jobs
tail -f live.log | grep --line-buffered "WARNING"
```

Press `Ctrl+C` again, then:

```bash
jobs
fg %1
```

The job is now in the foreground. Press `Ctrl+Z` to pause it, then:

```bash
jobs
bg %1
jobs
kill %1
jobs
```

Finally, find a process by name:

```bash
py make_fake_log.py --epochs 300 --delay 1 > live.log 2>&1 &
ps aux | grep make_fake
kill <PID-you-found>
```

**Check:**

- 4a. When you pressed `Ctrl+C` during `tail -f`, did training stop? How did you check?
- 4b. What's the difference between `Ctrl+C` and `Ctrl+Z`?
- 4c. What is a PID, and when would you use `kill <PID>` instead of `kill %1`?
- 4d. Why does `tail -f ... | grep` need `--line-buffered`? (Try it without the flag and compare.)
- 4e. In your own words: when do you use `&`, when `nohup`, and when `tmux`?

---

## Mission 5: tmux (in WSL Ubuntu)

**Concepts:** sessions, panes, detach/reattach.

tmux keeps terminal sessions alive on their own. On a rented cloud GPU, this is how a 10-hour training run survives your laptop going to sleep. Git Bash doesn't have tmux, but your WSL Ubuntu does.

**Predict:** You start a countdown in tmux and then detach. Is it still counting while you're detached?

**Run:**

```bash
wsl
cd /mnt/d/ai-engineering-from-scratch/learning-artifacts/00-10-terminal-and-shell
tmux new -s practice
```

Inside tmux (the prefix is `Ctrl+B`: press it, release it, then press the next key):

| Do this | Keys |
|---|---|
| Split top/bottom | `Ctrl+B` then `"` |
| Split left/right | `Ctrl+B` then `%` |
| Move between panes | `Ctrl+B` then an arrow key |
| Detach | `Ctrl+B` then `d` |

Build this layout:

- **Pane 1:** `python3 make_fake_log.py --epochs 300 --delay 1 > wsl.log 2>&1` (in WSL it *is* `python3`)
- **Pane 2:** `watch -n1 nvidia-smi` (if that fails in WSL, use `watch -n1 date`)
- **Pane 3:** `tail -f wsl.log`

Then detach, look around, and come back:

```bash
tmux ls
tmux attach -t practice
```

Clean up afterwards with `tmux kill-session -t practice`.

**Check:**

- 5a. Was training still running after you reattached? How could you tell?
- 5b. What would happen to pane 1's training if you'd used `&` in a normal terminal and then closed the window?

---

## Mission 6: Watch your GPU

**Concepts:** `nvidia-smi`, query flags, CSV output.

This machine has an NVIDIA GPU, so you can do this for real in Git Bash.

**Predict:** How much GPU memory is in use right now, with nothing training?

**Run:**

```bash
nvidia-smi
nvidia-smi --query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu --format=csv
nvidia-smi --query-compute-apps=pid,name,used_memory --format=csv
```

**Check:**

- 6a. What's your GPU's name and total memory?
- 6b. Which processes are using GPU memory right now? (Windows itself and Rhino may show up.)
- 6c. Why is the `--query ... --format=csv` form more useful than plain `nvidia-smi` when you want to pipe the output into something?

---

## Mission 7: Aliases and functions

**Concepts:** `alias`, shell functions, `source`, `~/.bashrc`.

An alias is a nickname for a command. A function is a small reusable script with arguments.

**Predict:** You define an alias in one Git Bash window. Does a *new* Git Bash window know it?

**Run.** Create `my_aliases.sh` in this folder with your own editor, containing:

```bash
alias ll='ls -la'
alias gpu='nvidia-smi --query-gpu=name,utilization.gpu,memory.used,memory.total --format=csv,noheader'

lowest() {
    grep "loss" "$1" | sort -k4 -n | head -1
}
```

Then:

```bash
source my_aliases.sh
ll
gpu
lowest train.log
type ll
type lowest
```

Open a **new** Git Bash window and try `ll` again.

**Check:**

- 7a. What happened in the new window? Why?
- 7b. What would you change so that your aliases load in every new window? (Don't do it yet. We'll decide together.)
- 7c. Look at the course file `phases/00-setup-and-tooling/10-terminal-and-shell/code/shell_aliases.sh`. Pick two aliases you'd actually use, and one that won't work in Git Bash. Explain why it won't work.

---

## Mission 8: SSH config (syntax practice, no server needed)

**Concepts:** `ssh`, `~/.ssh/config`, `ssh -G`, `scp`.

When you rent a cloud GPU, you connect over SSH. A config entry saves you typing the IP address, user name and key every time.

**Predict:** You haven't got a server. Can SSH still tell you what it *would* do?

**Run:**

```bash
mkdir -p ~/.ssh
```

Create `~/.ssh/config` with your editor, containing:

```
Host gpu
    HostName localhost
    User practice
    Port 22
```

Then:

```bash
ssh -G gpu | grep -E "^(hostname|user|port) "
```

**Check:**

- 8a. What did `ssh -G` print for hostname, user and port?
- 8b. Write (don't run) the `scp` command that copies `train.log` to `~/logs/` on host `gpu`.
- 8c. What does `ssh -L 8888:localhost:8888 gpu` do, and why would you want it for Jupyter?

---

## Mission 9: Capstone: compare two experiments

Run two "experiments" with different learning rates:

```bash
py make_fake_log.py --lr 0.001 --seed 1 > exp_slow.log 2>&1
py make_fake_log.py --lr 0.01  --seed 1 > exp_fast.log 2>&1
```

Answer each question with **one pipeline**, and write the command and its answer in `my-answers.md`:

- 9a. The final accuracy of each experiment, in one command. (Hint: `grep` can read several files at once.)
- 9b. Which experiment reached loss below `1.0` first, and at which epoch?
- 9c. Show the accuracy lines of both side by side: `diff <(grep acc exp_slow.log) <(grep acc exp_fast.log) | head`. What does `<( ... )` do?
- 9d. Count the warnings across *all* `.log` files in this folder.
- 9e. Find the 3 largest files in this folder. (Hint: `du -h * | sort -rh | head -3`)

---

## Done checklist

- [ ] I can explain stdout vs stderr, and send each one where I want.
- [ ] I can build a `grep | awk | sort | head` pipeline to answer a question about a log.
- [ ] I can run something in the background, watch it live, and stop it.
- [ ] I can make, detach from and reattach to a tmux session with 3 panes.
- [ ] I can read GPU usage with `nvidia-smi`.
- [ ] I can write an alias and a function, and I know why they disappear in a new window.
- [ ] I can read an SSH config entry and explain `scp` and port forwarding.

The `.log` files you create here are practice output, so you can delete them at any time.
