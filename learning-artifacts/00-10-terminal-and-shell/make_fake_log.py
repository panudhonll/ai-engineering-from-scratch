"""Fake training run for terminal practice.

Prints one line per epoch to stdout, and warnings/errors to stderr,
like a real training script. Nothing is actually trained.

Examples (Git Bash):
    py make_fake_log.py                      # 50 epochs, instant
    py make_fake_log.py --epochs 20 --delay 1   # 1 second per epoch (for tail -f)
    py make_fake_log.py --lr 0.01 --seed 2   # a different "experiment"
"""

import argparse
import math
import random
import sys
import time

parser = argparse.ArgumentParser()
parser.add_argument("--epochs", type=int, default=50)
parser.add_argument("--delay", type=float, default=0.0, help="seconds to wait per epoch")
parser.add_argument("--lr", type=float, default=0.001, help="learning rate (changes the curve)")
parser.add_argument("--seed", type=int, default=0)
args = parser.parse_args()

random.seed(args.seed)
speed = 20 * args.lr  # bigger learning rate -> loss falls faster
acc = 0.10

print(f"starting run lr={args.lr} epochs={args.epochs}", flush=True)
for epoch in range(1, args.epochs + 1):
    loss = 2.5 * math.exp(-speed * epoch) + random.uniform(0.0, 0.08)
    acc = min(0.99, 1 - loss / 2.6 + random.uniform(-0.02, 0.02))
    print(f"epoch {epoch}/{args.epochs} loss: {loss:.4f} acc: {acc:.4f}", flush=True)

    if random.random() < 0.15:
        print(f"WARNING epoch {epoch}: GPU memory at {random.randint(85, 97)}%", file=sys.stderr, flush=True)
    if epoch == args.epochs // 2:
        print(f"ERROR epoch {epoch}: dataloader worker crashed, restarting", file=sys.stderr, flush=True)

    time.sleep(args.delay)

print(f"final_accuracy={acc:.4f}", flush=True)
