# 🧠 Solving a 4x4 Maze with MyCobot Pro 600

This project demonstrates how to program and control the **MyCobot Pro 600** to autonomously **solve a 4x4 maze** using vision, path planning, and digital twin simulation.  
The robot identifies the maze entrance and exit from a camera image, computes the optimal path, simulates it in the digital twin, and then executes it in the real world.

---

## ⚙️ Pre-Requisites

Before starting this project, ensure that you have:
  
- ✅ A working **MyCobot Pro 600 Digital Twin** in MATLAB, ROS, or Blender.  
- ✅ Verified that the **physical robot** is calibrated and functional.  
- ✅ (Optional) Workspace aligned using **ArUco markers** for better precision.

📚 Helpful Links:
- [Robot Calibration Guide](https://www.elephantrobotics.com/en/mycobot-pro-600/)  
- [Camera Calibration for ArUco](https://docs.opencv.org/master/dc/dbb/tutorial_py_calibration.html)  
- [Detecting ArUco Markers in OpenCV](https://docs.opencv.org/master/d5/dae/tutorial_aruco_detection.html)  

---

## 🎯 Project Objective

The objective is to **solve 4x4 rectangular mazes** using the MyCobot Pro 600.  
The system must:

1. Capture an image of the maze from the **AI Kit camera**.  
2. **Detect** the maze entrance, path, and exit automatically.  
3. **Compute** the straight-line path through the maze using an algorithm.  
4. **Simulate** the motion on the robot’s digital twin for verification.  
5. **Execute** the movement physically on the real robot.

---

## 🎓 Learning Objectives

This project helps students learn:
- Robot **path planning** and **waypoint generation**.  
- Image processing and maze solving algorithms.  
- Integration between a **digital twin** and a **real robot**.  
- Real-world robot control and safety validation.  

---

## 📖 Literature References

| Topic | Description | Link |
|-------|--------------|------|
| MATLAB TCP/IP | Communication setup | [Learn More](https://www.mathworks.com/help/instrument/tcpip.html) |
| ArUco Markers | Marker overview | [Overview](https://docs.opencv.org/master/d5/dae/tutorial_aruco_detection.html) |
| MATLAB Robot Modeling | Orbis Robotics playlist | [Watch here](https://www.youtube.com/@orbisrobotics) |
| Simscape Multibody | Robot simulation in MATLAB | [Learn here](https://www.mathworks.com/products/simscape.html) |
| Robot Kinematics | Forward & inverse kinematics | [MATLAB Docs](https://www.mathworks.com/help/robotics/ref/rigidbodytree.html) |
| ROS URDF | Robot description format | [URDF Tutorial](https://wiki.ros.org/urdf/Tutorials) |
| ROS Simulation | Kinematics and IKFast | [IKFast Module](https://wiki.ros.org/ikfast) |
| Maze Solving | Watershed, BFS, A* methods | [Python Maze Solvers](https://en.wikipedia.org/wiki/Maze-solving_algorithm) |

---

## 🧩 Project Details

### 1️⃣ Maze Generation & Solving

#### 🌀 Maze Generation
- Use the **4x4 Maze Generator Tool**.
- Maze must have:
  - Width: 4 cells
  - Height: 4 cells
  - No inner walls (inner width/height = 0)
  - Start: top or bottom (not inner cell)
  - E/R parameters between 0–100

Ensure the maze fits within a **3.5×3.5 inch workspace**.

#### 🧮 Maze Solving Algorithm
- The algorithm should:
  - Take the maze **image** as input.
  - Compute the **solution path** automatically.
  - Extract **waypoints** (x, y coordinates) for the robot.
  - Convert pixel coordinates to real-world workspace coordinates.

Example concept (Python):
```python
# Pseudocode for maze solving
maze = read_maze_image("maze.png")
entrance, exit = find_maze_edges(maze)
path = bfs_solve(maze, entrance, exit)
waypoints = convert_to_workspace(path)
```

---

### 2️⃣ Digital Twin Path Planning

#### 🧠 Digital Twin Setup
- Forward Kinematics → Compute end-effector position from joint angles.  
- Inverse Kinematics → Compute joint angles from end-effector position.  

💡 **Important:**  
Never send coordinates directly to the robot — always use inverse kinematics.

#### 🧭 Path Planning
- Plan the **end-effector trajectory** through all waypoints.
- Maintain a home position near the maze without blocking the camera.
- Start position (top/bottom) is assigned by the examiner.
- After completion, robot returns to **home position**.

---

### 3️⃣ Execution and Recording

#### ⚡ System Setup
1. Connect **AI Kit camera** and ensure live video feed.  
2. Connect the robot to your PC via **Ethernet**.  
3. Enable **socket communication** (TCP/IP).  

#### 💻 Socket Programming
Use Python or MATLAB to navigate between waypoints.

Example (Python):
```python
import socket, time

HOST = "192.168.1.10"
PORT = 9000
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

for wp in waypoints:
    cmd = f"MOVL {wp[0]} {wp[1]} {wp[2]} 0 0 0\n"
    s.sendall(cmd.encode())
    time.sleep(2)

s.close()
```

#### 🎥 Recording
- Record the full execution showing:
  - The **digital twin simulation**
  - The **real robot movement**
- Ensure both trajectories are visually aligned.

---

## 🧾 Demonstration Judgement Criteria

| Criterion | Description |
|------------|--------------|
| ✅ **Digital Twin Accuracy** | Robot path in simulation matches physical execution |
| 🦾 **Safety & Precision** | End effector maintains 10–20 cm clearance |
| 🚀 **Path Smoothness** | Motion follows the expected straight-line path |
| 🧩 **Algorithm Design** | Unique, robust maze-solving logic |
| 🧠 **Reliability** | Consistent execution across multiple 4×4 mazes |

---