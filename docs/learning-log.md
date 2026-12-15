# Learning log

A few lines per session: what I did and what I learned.

## 2026-12-15: Project setup
- Set up the repo structure: `src/` layout, tests, data, results, plus placeholders for firmware and the web viewer.
- **src layout + `pip install -e .`**: the code is installed as a real package, so scripts, notebooks and tests all import `imu_estimator` the same way and no `sys.path` hacks are needed.
- **.gitignore for data and secrets**: big datasets and keys never reach the public repo.
- Plan: start with a public dataset that has ground truth, so I can *measure* filter error, not just eyeball it.
