# Data

- Put full downloaded datasets in `data/raw/`. Git ignores that folder, so they never reach GitHub.
- Only small sample files (a few hundred KB) go in `data/` itself, so tests and the README examples work after a fresh clone.
- Record the source and licence of every dataset here.

## BROAD: Berlin Robust Orientation Estimation Assessment Dataset

| | |
|---|---|
| Source | https://github.com/dlaidig/broad (folder `data_hdf5/`) |
| Paper | Laidig, Caruso, Cereatti, Seel, "BROAD – A Benchmark for Robust Inertial Orientation Estimation", *Data* 6(7), 2021. doi:10.3390/data6070072 |
| Licence | CC BY 4.0 (free to use with attribution) |
| Content | 39 trials (rotation, translation, combined, plus magnetic and motion disturbances), 9-axis IMU + optical motion-capture ground truth |
| Sampling rate | ≈ 285.7 Hz (stored per file in the `sampling_rate` attribute) |

### Fields in each `.hdf5` file
| Name | Shape | Unit / meaning |
|------|-------|----------------|
| `imu_gyr` | (N, 3) | angular rate, rad/s |
| `imu_acc` | (N, 3) | acceleration, m/s² |
| `imu_mag` | (N, 3) | magnetic field, µT |
| `opt_quat` | (N, 4) | ground-truth orientation, unit quaternion (w, x, y, z), ENU frame |
| `opt_pos` | (N, 3) | position, m |
| `movement` | (N,) | bool: True = part of the movement phase (use these samples for errors) |
| attribute `sampling_rate` | scalar | Hz |

### Download one trial
Save the files to `data/raw/broad/`. Start with `01_undisturbed_slow_rotation_A.hdf5` (~4 MB): open it on GitHub and click **Download raw file**.
