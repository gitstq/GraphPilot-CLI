"""
GraphPilot-CLI - Setup and installation script.
Zero external dependencies required.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="graphpilot-cli",
    version="1.0.0",
    description="Lightweight Terminal Graph Network Analysis & Intelligent Investigation Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="LobsterDev",
    author_email="lobster-dev@users.noreply.github.com",
    url="https://github.com/gitstq/GraphPilot-CLI",
    license="MIT",
    python_requires=">=3.8",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    entry_points={
        "console_scripts": [
            "graphpilot=graphpilot.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Scientific/Engineering",
        "Topic :: Security",
        "Topic :: Utilities",
        "Typing :: Typed",
    ],
    keywords=["graph", "network", "analysis", "cli", "visualization", "investigation",
              "centrality", "path-finding", "community-detection", "cybersecurity"],
)
