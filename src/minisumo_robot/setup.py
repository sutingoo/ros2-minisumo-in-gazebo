from setuptools import setup
import os
from glob import glob

package_name = 'minisumo_robot'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],

    data_files=[

        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        ('share/' + package_name, ['package.xml']),

        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.py')),

        (os.path.join('share', package_name, 'urdf'),
            glob('urdf/*')),

        (os.path.join('share', package_name, 'config'),
            glob('config/*')),

        (os.path.join('share', package_name, 'worlds'),
            glob('worlds/*')),
    ],

    install_requires=['setuptools'],
    zip_safe=True,

    maintainer='cesar',
    maintainer_email='cesarflmartinez@gmail.com',

    description='Minisumo Robot',

    license='Apache License 2.0',

    tests_require=['pytest'],

    entry_points={
        'console_scripts': [
            'keyboard_control = minisumo_robot.keyboard_control:main',
        ],
    },
)
