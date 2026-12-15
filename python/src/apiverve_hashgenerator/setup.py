from setuptools import setup, find_packages

import os
lib_folder = os.path.dirname(os.path.realpath(__file__))
requirements_file = os.path.join(lib_folder, 'requirements.txt')
install_requires = ["requests >= 2.25.1", "setuptools >= 56.0.0"]
if os.path.exists(requirements_file):
    with open(requirements_file, 'r') as f:
        install_requires = f.read().splitlines()

setup(
    name='apiverve_hashgenerator',
    version='1.2.8',
    packages=find_packages(),
    include_package_data=True,
    install_requires=install_requires,
    description='Hash Generator computes cryptographic hashes for any text string across algorithms such as MD5, SHA-256, SHA-512, SHA3 and BLAKE2. It outputs digests for single or multiple algorithms in one request, by GET or, for long text, as a POST JSON body.',
    author='APIVerve',
    author_email='hello@apiverve.com',
    url='https://apiverve.com/marketplace/hashgenerator?utm_source=pypi&utm_medium=referral&utm_content=homepage',
    classifiers=[
        'Programming Language :: Python :: 3',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)