from setuptools import setup, find_packages

setup(
    name='tookahthashootahs-vpn',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        # List your project's dependencies here
        # 'somepackage',
    ],
    entry_points={
        'console_scripts': [
            'tookahthashootahs=tookahthashootahs.cli:main',
        ],
    },
    author='E8SPC4-AzazeL',
    description='A VPN application for Tookahthashootahs',
    url='https://github.com/E8SPC4-AzazeL/Tookahthashootahs-VPN',
)