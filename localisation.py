from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
import os

def generate_launch_description():
    # Map file path (update after saving SLAM map)
    map_file = os.path.expanduser('~/turtlebot3_map.yaml')
    
    return LaunchDescription([
        # SLAM Toolbox (Online mapping)
        Node(
            package='slam_toolbox',
            executable='online_async_slam_toolbox_node',
            name='slam_toolbox',
            output='screen',
            parameters=[{'use_sim_time': True}]
        ),

        # AMCL (particle filter localization)
        Node(
            package='nav2_amcl',
            executable='amcl',
            name='amcl',
            output='screen',
            parameters=[
                {'use_sim_time': True},
                {'map_topic': '/map'},
                {'scan_topic': '/scan'},
                {'min_particles': 500},
                {'max_particles': 2000}
            ]
        ),

        # RViz for visualization
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', os.path.join(
                os.path.dirname(__file__), '../rviz/turtlebot3.rviz')]
        )
    ])
