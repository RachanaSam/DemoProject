"""
DECORATORS
A decorator is a function that takes another function as input, wraps it
with extra behaviour, and returns the wrapped version -- without editing
the original function's source code.
"""
def decorator(func):
    def wrapper():
        print()