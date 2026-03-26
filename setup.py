"""
Setup script for test_scripts package.
"""

from setuptools import setup, find_packages

setup(
    name="test_scripts",
    version="1.0.0", 
    description="A simple test package that prints Hello World",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="sjcarey",
    author_email="your.email@example.com",
    url="https://github.com/sjcarey/test_scripts",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "test-hello=test_scripts.hello:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers", 
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.8",
)