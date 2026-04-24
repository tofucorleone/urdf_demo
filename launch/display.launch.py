from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os
import subprocess

def generate_launch_description():
    pkg = get_package_share_directory('urdf_demo')
    urdf_file = os.path.join(pkg, 'urdf', 'my_robot.urdf.xacro')

    # Convertir xacro en urdf
    urdf = subprocess.check_output(['xacro', urdf_file]).decode()

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': urdf}],
            output='screen'
        ),
        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui',
            output='screen'
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            output='screen'
        ),
    ])
