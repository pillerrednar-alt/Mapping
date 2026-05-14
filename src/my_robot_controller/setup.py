from setuptools import setup
from glob import glob

package_name = 'my_robot_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='student',
    maintainer_email='student@todo.todo',
    description='My robot controller package',
    license='MIT',
    tests_require=['pytest'],

    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch',
            glob('launch/*.launch.py')),
        ('share/' + package_name + '/worlds',
            glob('worlds/*.world')),
    ],

    entry_points={
        'console_scripts': [
            'test_node = my_robot_controller.my_first_node:main',
            'draw_circle = my_robot_controller.draw_circle:main',
            'pose_sub = my_robot_controller.pose_subscriber:main',
            'turtle_controller = my_robot_controller.turtle_controller:main',
            'mapping = my_robot_controller.mapping:main',
        ],
    },
)
