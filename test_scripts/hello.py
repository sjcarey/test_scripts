"""
Hello module for test_scripts package.

Simple module that prints "Hello World" for testing purposes.
"""

def say_hello(name=None):
    """
    Print a hello message.
    
    Args:
        name (str, optional): Name to greet. If None, prints "Hello World!"
    """
    if name:
        print(f"Hello {name}!")
    else:
        print("Hello World!")

def main():
    """Main function for command line usage."""
    say_hello()

if __name__ == "__main__":
    main()