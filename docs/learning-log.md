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

## 2026-12-26: First look at the data (Jupyter)
- **Notebooks:** cells run one at a time with Shift+Enter, and variables stay in memory in the order cells were run. Use "Restart and Run All" to check the notebook works top to bottom.
- **HDF5:** `f.keys()` lists the datasets (big arrays); `f.attrs` holds small labels like the description and `sampling_rate`. `f.keys` vs `f.keys()`: the method vs calling it.
- **Array shape (56940, 3):** rows = moments in time, columns = x, y, z. 56940 / 285.7 Hz ≈ 199 s. Time axis: `np.arange(N) / fs` (vectorised, no loop).
- **Gyro plot:** still at 0–33 s and 160–199 s (useful for calibration); peaks ~5.6 rad/s ≈ 320°/s.
- **Accel plot:** at rest z ≈ 9.8 (gravity, lying flat). During motion, gravity moves between axes as the IMU tilts.
- **|acc| = norm of each row:** ≈ 9.8 when still, 4.5–16 during motion. Gravity's length never changes, so |acc| far from 9.81 means real motion. This is why filters trust the accelerometer less during movement.
- Vocabulary: **attitude** = orientation (not altitude); this project is a small AHRS.
