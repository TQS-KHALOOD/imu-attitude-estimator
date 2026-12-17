# Learning log

A few lines per session: what I did and what I learned.

## 2026-12-15: Project setup
- Set up the repo structure: `src/` layout, tests, data, results, plus placeholders for firmware and the web viewer.
- **src layout + `pip install -e .`**: the code is installed as a real package, so scripts, notebooks and tests all import `imu_estimator` the same way and no `sys.path` hacks are needed.
- **.gitignore for data and secrets**: big datasets and keys never reach the public repo.
- Plan: start with a public dataset that has ground truth, so I can *measure* filter error, not just eyeball it.

## 2026-12-16: Choosing a dataset
- Merged my first pull request (squash and merge), so `main` now has the project setup.
- Chose **BROAD**: real 9-axis IMU data with optical motion-capture ground truth, CC BY 4.0. Ground truth turns "the filter looks OK" into a measured error number.
- HDF5 files can describe themselves: the units and sampling rate are stored in the file's attributes. Always check units before doing any maths (rad/s vs °/s is a classic bug).

## 2026-12-17: Dev environment (WSL + VS Code)
- **IMU attitude estimation:** gyro = smooth but drifts, accel = knows "down" but noisy, mag = heading but disturbed. A filter fuses them.
- **Git:** HEAD = where I am now. `origin/...` = snapshot of GitHub from my last fetch. With two machines, GitHub is the hub: pull at the start, push at the end.
- **Line endings:** Windows uses CRLF, Linux/Mac use LF. Working inside WSL avoids the problem.
- **WSL + VS Code:** install VS Code on Windows (Add to PATH) + the WSL extension, then `code .` from WSL. Check "WSL: Ubuntu" in the bottom-left.
- **Ubuntu needs `python3-venv`** (installed with `sudo apt`, because system changes need root). `apt update` refreshes the package list; `apt install X` installs X.
- **Python REPL:** `python3` alone opens it; `exit()` leaves. Leading spaces → IndentationError, because indentation is syntax in Python.
- Result: venv works, `pytest` → 1 passed, trial 01 downloaded and git-ignored.
