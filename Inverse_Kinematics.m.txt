% Clear workspace and set Python environment
clc;
clear;

% Define the text file containing waypoint coordinates
waypoints_file = "C:\Users\sanka\Desktop\RAS-545-FinalProject\Solved\Real_World_Waypoints.txt";

% Initialize storage for waypoints
path_in_mm = [];

% Read waypoints from the text file
fileID = fopen(waypoints_file, 'r');
if fileID == -1
    error('Could not open the file: %s', waypoints_file);
end

while ~feof(fileID)
    line = fgetl(fileID);
    if contains(line, 'Waypoint')
        % Extract coordinates from the line using regular expressions
        coords = regexp(line, '\((-?\d+\.?\d*),\s*(-?\d+\.?\d*)\)', 'tokens');
        if ~isempty(coords)
            path_in_mm = [path_in_mm; str2double(coords{1})]; % Append to path
        end
    end
end
fclose(fileID);

% Define origin and adjust path coordinates
origin = [303, 251, 100]; % Example origin in mm
adjusted_path = [];
for i = 1:size(path_in_mm, 1)
    % Convert coordinates to robot frame (assuming Z = 100 by default)
    adjusted_path = [adjusted_path; double((path_in_mm(i, :) + origin(1:2)) / 1000), origin(3) / 1000];
end

% Load robot model and set up the inverse kinematics solver
end_effector = 'J6_Link';
robot = importrobot("C:\Users\sanka\Desktop\RAS-545-FinalProject\600\Hi.urdf");
gik = generalizedInverseKinematics;
gik.RigidBodyTree = robot;
gik.ConstraintInputs = {"position", "orientation"};
q0 = homeConfiguration(robot);

% Define orientation constraint
orientation_constraint = constraintOrientationTarget(end_effector);
orientation_constraint.TargetOrientation = eul2quat(deg2rad([0, 0, 180]));

% Initialize storage for joint configurations and interpolated positions
num_frames = 10;
joint_configurations = [];
gripper_positions = [];

% Initialize storage for joint angles
joint_angles = zeros(size(adjusted_path, 1), numel(q0));

% Solve IK for each waypoint in the path
current_target = q0;
for k = 1:size(adjusted_path, 1)
    % Set up position target constraint
    position_target_constraint = constraintPositionTarget(end_effector);
    position_target_constraint.TargetPosition = adjusted_path(k, :);

    % Solve inverse kinematics
    [solution, solutionInfo] = gik(current_target, position_target_constraint, orientation_constraint);

    if solutionInfo.Status ~= "success"
        warning(['IK failed at waypoint ', num2str(k), ' with status: ', solutionInfo.Status]);
        joint_angles(k, :) = NaN; % Mark as invalid
    else
        % Store joint angles
        joint_angles(k, :) = [solution.JointPosition]';
        current_target = solution; % Update only if successful
    end

    % Interpolate between waypoints if not the last one
    if k < size(adjusted_path, 1) && solutionInfo.Status == "success"
        next_target_constraint = constraintPositionTarget(end_effector);
        next_target_constraint.TargetPosition = adjusted_path(k + 1, :);

        [next_config, nextInfo] = gik(current_target, next_target_constraint, orientation_constraint);

        if nextInfo.Status == "success"
            % Get joint configurations for interpolation
            start_angles = [solution.JointPosition]';
            final_angles = [next_config.JointPosition]';

            % Linearly interpolate joint angles
            interpolated_angles = zeros(num_frames, numel(q0));
            for j = 1:numel(q0)
                interpolated_angles(:, j) = linspace(start_angles(j), final_angles(j), num_frames);
            end

            % Append joint configurations
            joint_configurations = [joint_configurations; interpolated_angles];
        else
            warning(['Interpolation failed between waypoints ', num2str(k), ' and ', num2str(k + 1)]);
        end
    end
end

% Display joint angles
disp('Joint Angles (radians):');
disp(joint_angles);

% Convert to degrees for readability
joint_angles_deg = rad2deg(joint_angles);
disp('Joint Angles (degrees):');
disp(joint_angles_deg);

% Visualization and animation of the robot following the path
figure;
show(robot, q0, 'PreservePlot', false);
hold on;
title('Robot Path Planning');
xlabel('X'); ylabel('Y'); zlabel('Z');
path_plot = plot3(adjusted_path(:, 1), adjusted_path(:, 2), adjusted_path(:, 3), 'r--');
robot_plot = plot3(0, 0, 0, 'bo');

% Animate the robot movement
while true
    for frame = 1:size(joint_configurations, 1)
        struct_path = q0;
        for joint_index = 1:6
            struct_path(joint_index).JointPosition = joint_configurations(frame, joint_index);
        end

        % Show robot configuration and update the plot
        show(robot, struct_path, 'PreservePlot', false);
        current_pos = tform2trvec(getTransform(robot, struct_path, end_effector));
        gripper_positions = [gripper_positions; current_pos];
        robot_plot.XData = gripper_positions(:, 1);
        robot_plot.YData = gripper_positions(:, 2);
        robot_plot.ZData = gripper_positions(:, 3);
        pause(0.05);
    end
end

hold off;
