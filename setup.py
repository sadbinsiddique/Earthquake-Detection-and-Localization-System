from setuptools import setup, find_packages
from typing import List

HYPEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    requirements = []
    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if line and line != HYPEN_E_DOT:
                requirements.append(line)
    return requirements

setup(
    name='earthquake_predictor',
    version='0.1.0',
    author='sadbinsiddique, mdjnaim, Tanviralam007',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
)