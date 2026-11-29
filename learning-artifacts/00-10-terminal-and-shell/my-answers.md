# Mission 9: Compare two experiments

Practice results from macOS with zsh on 2026-11-29. Both runs used seed `1` and 50 epochs.

## 9a. Final accuracy

```zsh
grep 'final_accuracy=' exp_slow.log exp_fast.log
```

The `0.001` run finished at `0.6263` (62.63%). The `0.01` run finished at `0.9800` (98.00%).

## 9b. First loss below 1.0

```zsh
grep 'loss:' exp_slow.log exp_fast.log | awk '$4 < 1.0' | sort -k2,2 -n | head -n 1
```

The `0.01` run crossed the threshold at epoch 5 with loss `0.9811`. The `0.001` run first crossed at epoch 48 with loss `0.9659`. The pipeline filters by loss, then sorts by epoch.

## 9c. Accuracy side by side

```zsh
diff -y <(grep ' acc:' exp_slow.log) <(grep ' acc:' exp_fast.log) | head -n 5
```

At epoch 1, the fast run reached 22.25% accuracy and the slow run reached 6.73%. Each `<(...)` gives `diff` a readable path for the output of a `grep` command.

## 9d. Warning count

```zsh
grep 'WARNING' *.log | wc -l
```

The learner built this pipeline and the tutor verified 145 warning lines across the logs in the folder at the time.

## 9e. Largest files by disk usage

```zsh
du -h * | sort -rh | head -n 3
```

The learner reported `tmux.log`, `live.log`, and `EXERCISE.md`, each at `16K` of disk usage.
