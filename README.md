# IMU Attitude Estimator

Estimating orientation (**roll, pitch, yaw**) from inertial sensor data (gyroscope, accelerometer and, later, magnetometer) and comparing attitude filters against ground truth.

> 🚧 Work in progress. See the roadmap below.

## Why
Attitude estimation sits at the core of every aircraft, drone and satellite. Gyroscopes drift over time and accelerometers are noisy. Each filter fuses them in a different way, and this project measures how well each one does.

## Filters (planned)
| Filter | Status |
|--------|--------|
| Accelerometer only / gyro integration (baselines) | ⏳ |
| Complementary filter | ⏳ |
| Madgwick / Mahony | ⏳ |
| Kalman / EKF | ⏳ |

## Project structure
```
src/imu_estimator/   Python package: data loading, calibration, filters
scripts/             run filters and generate plots
notebooks/           exploration and explanations
tests/               unit tests (pytest)
data/                small sample data
results/             plots and error metrics
docs/                notes and learning log
firmware/            microcontroller code (planned)
web/                 three.js 3D viewer (planned)
```

## Getting started
Requires **Python 3.12** (newest versions may lack prebuilt packages for h5py).
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Roadmap
Detailed progress and timeline: [docs/roadmap.md](docs/roadmap.md)

1. Load a public IMU dataset with ground-truth orientation
2. Calibration and baseline estimates
3. Complementary, Madgwick/Mahony and Kalman filters
4. Quantitative comparison (RMSE vs ground truth)
5. Web 3D viewer (JavaScript / three.js)
6. Embedded C/C++ implementation on a microcontroller
