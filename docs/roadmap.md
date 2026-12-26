# Roadmap

Progress tracker for the IMU Attitude Estimator. Tick items as they are done; update the chart when plans change.

## Timeline

```mermaid
gantt
    title IMU Attitude Estimator
    dateFormat YYYY-MM-DD
    axisFormat %b %Y

    section 0 · Setup
    Repo, tooling, PC + Mac setup        :done,   p0,  2026-12-15, 2026-12-19
    section 1 · Data
    Explore BROAD in a notebook          :active, p1a, 2026-12-19, 2026-12-28
    Loader io.py + raw-data plots        :        p1b, after p1a, 7d
    section 2 · Calibration
    Gyro bias + accel offsets            :        p2,  2027-01-04, 2027-01-13
    section Break
    Exams (small steps only)             :crit,   ex,  2027-01-14, 2027-01-29
    section 3 · Baselines
    Accel-only angles, gyro integration  :        p3,  2027-02-01, 2027-02-21
    section 4 · Filters
    Complementary filter                 :        p4a, 2027-02-22, 2027-03-14
    Madgwick / Mahony                    :        p4b, after p4a, 4w
    Kalman / EKF (stretch)               :        p4c, after p4b, 5w
    section 5 · Comparison
    Errors vs ground truth + plots       :        p5,  after p4c, 3w
    section 6 · Show it off
    README write-up for portfolio        :        p6a, after p5, 2w
    Web 3D viewer (three.js)             :        p6b, 2027-04-01, 2027-06-15
    Firmware on a real board (C/C++)     :        p6c, 2027-09-15, 2028-03-31
```

## Checklist

### Phase 0: Setup ✅
- [x] GitHub repo, folder structure, README, CLAUDE.md, learning log
- [x] Choose dataset (BROAD) and document it in `data/README.md`
- [x] PC: WSL + VS Code + Python 3.12 venv, tests pass
- [x] Mac: Python 3.12 venv, tests pass
- [x] Git identity uses the GitHub no-reply email on both machines

### Phase 1: Understand the data
- [x] Open the BROAD file in a notebook and list its contents
- [x] Read the file's description (`attrs["info"]`): units, sampling rate
- [x] Load gyro/accel arrays, build a time axis
- [x] Plot raw gyro and accel over time
- [ ] Plot the magnetometer over time
- [x] Plot \|acc\| over time: ≈ 10 when still, 4.5–16 during motion
- [ ] Measure mean \|acc\| in the still period (t < 30 s) and compare with 9.81
- [ ] Write `load_broad(path)` in `src/imu_estimator/io.py` + a test
- [ ] `scripts/plot_raw.py` saves `results/raw_trial01.png`

### Phase 2: Calibration
- [ ] Find still periods in the data
- [ ] Estimate gyro bias and remove it
- [ ] Check accelerometer offsets
- [ ] Tests for the calibration functions

### Phase 3: Baselines
- [ ] Roll/pitch from accelerometer only
- [ ] Angles from gyro integration (show the drift)
- [ ] Convert ground-truth quaternions to roll/pitch/yaw
- [ ] Plot both baselines against ground truth

### Phase 4: Filters
- [ ] Complementary filter
- [ ] Madgwick or Mahony (with magnetometer → yaw)
- [ ] Kalman / EKF (stretch goal)

### Phase 5: Comparison
- [ ] Error metric (RMSE in degrees) using the `movement` mask
- [ ] Results table for all methods
- [ ] Comparison plots saved in `results/`
- [ ] Run on more BROAD trials (incl. disturbed ones)

### Phase 6: Show it off
- [ ] README write-up: method, results table, plots, lessons
- [ ] Web 3D viewer in `web/` (JavaScript + three.js)
- [ ] Firmware in `firmware/`: read a real IMU, run a filter on the board
