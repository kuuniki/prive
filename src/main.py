#!/usr/bin/env python3

"""A simple module for the project.

This file demonstrates a minimal implementation that can be extended later.
"""

def hello(name: str = "world") -> str:
    """Return a greeting message.

    Args:
        name: The name to greet.

    Returns:
        A greeting string.
    """
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(hello())
