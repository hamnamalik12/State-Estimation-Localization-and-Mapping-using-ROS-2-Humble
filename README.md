# State Estimation, Localization and Mapping (ROS 2 Humble)

This repository contains a ROS 2–based implementation of state estimation, localization, mapping, and autonomous navigation for a mobile robot in a simulated environment. The robot generates an occupancy grid map using SLAM Toolbox, localizes itself using AMCL (Adaptive Monte Carlo Localization), and navigates autonomously from a start position to a goal using the Nav2 navigation stack.

The project is implemented using ROS 2 Humble, Gazebo, RViz2, and the TurtleBot3 Waffle platform.

---

## Features

- SLAM-based occupancy grid mapping
- Probabilistic localization using AMCL particle filter
- Autonomous navigation using Nav2
- Global and local costmap-based path planning
- Real-time obstacle avoidance
- RViz2 visualization of maps, robot pose, and paths
- Gazebo-based simulation environment
- Teleoperation-based exploration for mapping

---

## Algorithm Overview

The navigation system integrates mapping, localization, and path planning as follows:

### Mapping (SLAM Toolbox)

The robot is manually teleoperated to explore the environment. LiDAR and odometry data are used by SLAM Toolbox to incrementally build an occupancy grid map. Free space, obstacles, and unknown regions are continuously updated as the robot explores the workspace.

### Localization (AMCL)

After mapping, AMCL is used to localize the robot within the generated map. The particle filter estimates the robot’s pose by fusing odometry data with LiDAR scans. The filter corrects odometry drift and converges as distinctive features are observed in the environment.

### Navigation (Nav2)

Once localized, the robot autonomously navigates to predefined goal positions. The global costmap is used to plan an overall path considering static obstacles, while the local costmap adapts the robot’s trajectory in real time to avoid obstacles based on sensor data.

---

## Environment and Visualization

- Gazebo is used for physics-based simulation
- RViz2 is used for visualization of:
  - Occupancy grid map
  - AMCL particle cloud
  - Global and local costmaps
  - Planned paths and robot pose
- Minor pose vibrations may be observed in RViz due to localization uncertainty

---

## Launch Files

### SLAM and Localization Launch

This launch file starts:
- SLAM Toolbox (online mapping)
- AMCL localization
- RViz2 visualization

### Gazebo and Teleoperation Launch

This launch file starts:
- TurtleBot3 Gazebo world
- Keyboard teleoperation node for manual control

---

## System Requirements

- Ubuntu 22.04 LTS
- ROS 2 Humble Hawksbill
- Gazebo (compatible with ROS 2 Humble)
- TurtleBot3 packages
- Nav2 navigation stack
- SLAM Toolbox

---

## Known Limitations

- Localization may temporarily degrade in featureless regions
- Minor distortions can appear in SLAM maps due to odometry drift
- High computational load when running ROS 2 in Docker on Windows

---

## Results

The robot successfully:
- Generated a consistent occupancy grid map
- Localized accurately using AMCL
- Navigated autonomously from start to goal
- Avoided obstacles using global and local costmaps

Demo videos and launch files are included in the repository.

---


