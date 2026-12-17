# Copyright 2026 CME Research
# SPDX-License-Identifier: GPL-3.0-only

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.substitutions import (
    Command,
    EnvironmentVariable,
    FindExecutable,
    LaunchConfiguration,
    PathJoinSubstitution,
)

from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Declare arguments
    declared_arguments = []
    declared_arguments.append(
        DeclareLaunchArgument(
            'gui',
            default_value='false',
            description='Start RViz2 automatically with this launch file.',
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'use_mock_hardware',
            default_value='false',
            description='Start robot with mock hardware mirroring command to its states.',
        )
    )
    declared_arguments.append(
        DeclareLaunchArgument(
            'robot',
            default_value=EnvironmentVariable('ROBOT', default_value='cmexaiii'),
            description='Name of the robot.',
        )
    )
    use_mock_hardware = LaunchConfiguration('use_mock_hardware')
    robot = LaunchConfiguration('robot')

    robot_description_content = Command(
        [
            PathJoinSubstitution([FindExecutable(name='xacro')]),
            ' ',
            PathJoinSubstitution(
                [FindPackageShare('cmeresearch_description'), 'urdf', robot, ['robot.urdf.xacro']]
            ),
            ' ',
            'use_mock_hardware:=',
            use_mock_hardware,
        ]
    )

    robot_description = {
        'robot_description': ParameterValue(robot_description_content, value_type=str)
    }

    robot_controllers = PathJoinSubstitution(
        [
            FindPackageShare('cmeresearch_description'),
            'config',
            robot,
            'base_mecanum_controllers.yaml',
        ]
    )

    control_node = Node(
        package='controller_manager',
        executable='ros2_control_node',
        parameters=[robot_controllers],
        output='both',
    )
    robot_state_pub_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='both',
        parameters=[
            robot_description,
        ],
    )

    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
    )

    robot_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=[
            ['base_mecanum_controller'],
            '--param-file',
            robot_controllers,
            '--controller-ros-args',
            '-r /base_mecanum_controller/reference:=/base_mecanum_controller/cmd_vel',
            '--activate'
        ],
    )

    tf_odom_relay = Node(
        package='topic_tools',
        executable='relay',
        name='odom_tf_relay',
        parameters=[{
            'input_topic': '/base_mecanum_controller/tf_odometry',
            'output_topic': '/tf',
        }],
        output='screen',
    )

    # Delay start of joint_state_broadcaster after `robot_controller`
    # TODO(anyone): This is a workaround for flaky tests. Remove when fixed.
    delay_joint_state_broadcaster_after_robot_controller_spawner = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=robot_controller_spawner,
            on_exit=[joint_state_broadcaster_spawner],
        )
    )

    nodes = [control_node,
             robot_state_pub_node,
             robot_controller_spawner,
             delay_joint_state_broadcaster_after_robot_controller_spawner,
             tf_odom_relay]

    return LaunchDescription(declared_arguments + nodes)
