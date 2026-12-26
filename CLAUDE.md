# CLAUDE.md: IMU Attitude Estimator

## Goal
Estimate orientation (roll, pitch, yaw) from IMU data (gyroscope + accelerometer, later magnetometer) and compare filters against a reference.
This is a portfolio project for avionics internships (top target: EDGE, UAE, summer 2027), so it must look professional on GitHub.

## About me
- 1st-year Computer Science student, aiming for avionics (CS + aerospace/electrical).
- Learning Python, JavaScript and assembly this year.
- Started this project from zero (Dec 2026).
- **Exams 14–29 Jan 2027:** plan only small steps in that period.

## Setup and roadmap
- **Now:** Python only, using a **public dataset** with ground-truth orientation. No board yet.
- **Next semester:** JavaScript web 3D viewer (three.js) in `web/`.
- **Later (year 2, or earlier):** C/C++ firmware for my own board + IMU in `firmware/`.
- Visualisation: Matplotlib plots (saved to `results/`), Jupyter notebooks for exploring, live 3D view later.
- Machines: Windows PC with **WSL (Ubuntu)** + VS Code (WSL extension), and a Mac. GitHub syncs them: `git pull` at the start of a session, `git push` at the end. Keep the repo in the WSL home folder (`~/`), not `/mnt/c/`.

## Folder structure
```
src/imu_estimator/    Python package (the real code)
  io.py               load datasets (later: serial stream from a board)
  calibration.py      gyro bias, accelerometer offsets
  filters/            one module per filter
scripts/              command-line scripts: run a filter, make plots
notebooks/            exploration and explanations
tests/                pytest tests
data/                 small samples only; full datasets go in data/raw/ (git-ignored)
results/              generated plots and error tables
docs/                 learning log and notes
firmware/             C/C++ microcontroller code (planned)
web/                  three.js 3D viewer (planned)
```

## How to run
Use **Python 3.12** on both machines (newer versions like 3.15 lack prebuilt h5py wheels → install fails).
```bash
# Ubuntu/WSL only, once: sudo apt install python3-venv
# Mac, once: brew install python@3.12, then use python3.12 below
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt  # also installs this package in editable mode
pytest                           # run tests
jupyter lab                      # open notebooks
```

## How to work with me (rules for Claude)
- I'm learning: **explain WHY, not just what.** Keep it short and direct.
- When I say **"let me try"**, give a hint or a skeleton, not the full code.
- Build **step by step**. Never write the whole project in one go.
- This repo is **PUBLIC**: never commit personal info, keys or tokens.
- Commits: author is me (TQS-KHALOOD, GitHub no-reply email: `359655024+TQS-KHALOOD@users.noreply.github.com`). **No** Claude co-author or session lines in commit messages or PRs.
- At the end of each session: update the status below and `docs/roadmap.md` (checklist + Gantt chart), add a few lines to `docs/learning-log.md`, commit with a clear message, and push.

## Status
High-level only; the detailed checklist and timeline are in `docs/roadmap.md`.
- [x] Project setup: structure, requirements, README, CLAUDE.md
- [x] Choose a dataset and record it in `data/README.md` (BROAD)
- [ ] Read raw sensor data (or load a dataset) and plot it
- [ ] Calibrate: gyro bias, accelerometer offsets
- [ ] Roll/pitch from accelerometer only; angles from gyro integration (show the drift)
- [ ] Complementary filter
- [ ] Madgwick or Mahony filter
- [ ] Kalman / EKF (stretch goal)
- [ ] Compare filters against a reference, with plots and error numbers
- [ ] Optional: live 3D visualisation
- [ ] Write-up in README for my CV/portfolio

## Next step
Done so far: both machines set up (Python 3.12, tests pass). In `notebooks/01_explore_data.ipynb` (branch `feature/data-loader`, Mac): opened BROAD trial 01, read units, built `t`, plotted gyro, accel and |acc|.
1. Tidy the notebook: create `t` once in the loading cell, fix the |acc| plot (no legend, clearer title), then Kernel → Restart and Run All.
2. Measure mean |acc| for t < 30 s (boolean mask) and compare with 9.81.
3. Plot the magnetometer.
4. Then turn it into `load_broad(path)` in `io.py` + a test + `scripts/plot_raw.py`.
