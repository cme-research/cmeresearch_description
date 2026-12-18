# CME Research Robot Descriptions

This package contains URDF/Xacro descriptions for various robots developed by CME Robotics. It provides 3D models, physical properties, and controller configurations for simulation and visualization in ROS environments.


## Robot Models

The package includes the following robot models:

- **CMEXA III** (`cmexaiii`): mecanum drive, the main robot.
- **CMEXA Mini** (`cmexamini`): differential drive.
- **CMEXA** (`cmexa`): the first, small mecanum robot (0.2m x 0.13m x 0.15m).
- **UnicoMini** (`unicomini`): a compact mobile robot platform.
- **diffbot**: ros2_control demo robot.

ROS 2 Jazzy. The ros2_control block of every model uses the `cmexa_base`
hardware plugin; its component name `cmexa_base` sets the wheel topics
(`/cmexa_base/<wheel>/...`), which cmeresearch_bringup relies on.

Each robot model includes:
- URDF/Xacro description files
- STL mesh files for visualization and collision detection
- Physical properties (dimensions, mass, inertia)
- Gazebo simulation configurations

## Installation

### Prerequisites

- ROS 2 Jazzy
- xacro package
- robot_state_publisher package

### Building from Source

1. Clone this repository into your ROS workspace:
   ```bash
   cd ~/ros2_ws/src
   git clone https://github.com/cme-research/cmeresearch_description.git
   ```

2. Build the package:
   ```bash
   cd ~/ros2_ws
   colcon build --packages-select cmeresearch_description
   ```

3. Source the workspace:
   ```bash
   source ~/ros2_ws/install/setup.bash
   ```

### Docker

The package includes Docker configurations for both amd64 and arm64v8 architectures:

- For amd64:
  ```bash
  cd docker/amd64
  ./build.sh
  ./run.sh
  ```

- For arm64v8:
  ```bash
  cd docker/arm64v8
  ./build.sh
  ./run.sh
  ```

## Usage

### Visualizing Robot Models

To visualize a robot model in RViz:

```bash
ros2 launch cmeresearch_description cmexaiii_mecanum.launch.py gui:=true
```

### Tests

```bash
colcon test --packages-select cmeresearch_description --ctest-args -LE linter --pytest-args -m "not linter"
```

`test/test_urdf.py` expands every robot's xacro and checks joints and the
ros2_control block.

## License

GPL-3.0-only, see [LICENSE](LICENSE). `launch/diffbot.launch.py` and
`launch/cmexamini_diff.launch.py` derive from ros2_control_demos and stay under
Apache-2.0 ([LICENSE-Apache-2.0](LICENSE-Apache-2.0)).

## Contributing

Contributions to improve the robot descriptions or fix issues are welcome. Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Contact

For more information, please contact:
- Email: info@cme-robotics.com
- Website: https://cme-robotics.com
