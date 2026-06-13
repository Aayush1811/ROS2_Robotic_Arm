from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aayush1819',
    maintainer_email='aayush1819@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            
            "UR10_Pos_Publisher = my_py_pkg.pos_pub:main",
            "UR10_keyboard_publisher = my_py_pkg.keyboard_pos_pub:main",
            "joint_pos_pub = my_py_pkg.joint_pos_pub:main",
            "joy_node = my_py_pkg.joystick:main",
            "keyboard_coordinate_pub = my_py_pkg.keyboard_coordinate_pub:main"
        ],
    },
)
