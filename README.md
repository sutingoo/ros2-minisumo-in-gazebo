# Virtual Minisumo Robot Prototype in ROS 2 Humble

This repository contains the workspace for the modeling, configuration, and virtual simulation of a **Mini Sumo** competition robot using **ROS 2 Humble** and **Gazebo**.

The project implements a differential drive locomotion system controlled through dynamic ROS 2 nodes.

---

# Project Status and Features

The development focuses on accurately replicating the physical dynamics and control behavior of a Mini Sumo combat robot within a controlled simulation environment.

## Development Phases

### 1. Kinematic Modeling and Environment (Completed)

- **URDF Design:**  
  Creation of the robot structural description (`minisumo.urdf`), defining chassis, wheels, masses, inertias, and collision properties oriented toward realistic physics simulation.

- **Controller Configuration:**  
  Implementation of control parameters for a differential drive system (`diff_drive.yaml`).

### 2. Control Systems and Teleoperation (Current Stage)

- **Actuator Mapping:**  
  Configuration of Gazebo plugins for immediate response to angular and linear velocity commands (`geometry_msgs/msg/Twist`).

- **Custom Teleoperation Node:**  
  Development of a Python executable node (`keyboard_control.py`) for keyboard interaction with the robot, optimized to reduce simulation latency effects.

---

# Workspace Architecture

The package structure follows the official ROS 2 development standards for embedded and robotic systems using `ament_python`.

```text
minisumo_ws/
└── src/
    └── minisumo_robot/
        ├── package.xml
        ├── setup.py
        ├── resource/
        │   └── minisumo_robot
        ├── minisumo_robot/
        │   ├── __init__.py
        │   └── keyboard_control.py
        ├── launch/
        │   └── sim.launch.py
        ├── urdf/
        │   └── minisumo.urdf
        ├── config/
        │   └── diff_drive.yaml
        └── worlds/
            └── dohyo.world
```

---

# Installation and Execution

## Prerequisites

- **Operating System:** Ubuntu 22.04 LTS
- **Middleware:** ROS 2 Humble
- **Simulator:** Gazebo

---

## Deployment Instructions

### Terminal 1

```bash
# Navigate to the workspace root
cd ~/minisumo_ws

# Build the package
colcon build --packages-select minisumo_robot

# Source workspace environment
source install/setup.bash

# Launch simulation
ros2 launch minisumo_robot sim.launch.py
```

### Terminal 2

```bash
# Source ROS 2 environment
source /opt/ros/humble/setup.bash

# Enter workspace
cd ~/minisumo_ws

# Source workspace environment
source install/setup.bash

# Run keyboard control node
ros2 run minisumo_robot keyboard_control
```

---

# Upcoming Milestones (Roadmap)

In order to migrate the system from manual control toward a fully autonomous competition platform, the following integrations are planned:

- [ ] **Sensor Fusion:**  
  Integration of infrared sensors for dohyo border detection.

- [ ] **Distance Sensors:**  
  Addition of simulated ultrasonic or Time-of-Flight (ToF) sensors for opponent localization.

- [ ] **Finite State Machine (FSM):**  
  Development of the autonomous behavior node:
  - Search
  - Attack
  - Edge avoidance

- [ ] **ROS 2 Control Integration:**  
  Migration toward more advanced controllers for both simulation and real hardware.

---

# Technologies Used

- ROS 2 Humble
- Gazebo
- Python
- URDF
- RViz2
- colcon
- Ubuntu 22.04

---

# Author

Developed by César Flores  
Mechatronics Engineering Student — Universidad Tecnológica del Perú (UTP)
