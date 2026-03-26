# Test Scripts

A simple test repository to verify GitHub repository creation functionality.

## Description

This repository contains a basic Python package that prints "Hello World" - used as a test to ensure repository creation and setup is working correctly.

## Installation

```bash
git clone https://github.com/sjcarey/test_scripts.git
cd test_scripts
pip install -e .
```

## Usage

```python
from test_scripts import hello
hello.say_hello()
```

Or run directly:

```bash
python -c "from test_scripts import hello; hello.say_hello()"
```

## Structure

```
test_scripts/
├── README.md
├── setup.py
├── requirements.txt
└── test_scripts/
    ├── __init__.py
    └── hello.py
```

## Purpose

This is a test repository to verify that GitHub repository creation is working properly.