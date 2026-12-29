# Before yield is the start of the block, after yield is the end
from contextlib import contextmanager


@contextmanager
def lesson(topic):
    print(f"Start of {topic}")
    try:
        yield                      # the with block runs here
    finally:
        print(f"End of {topic}")   # runs even after an error


with lesson("Python"):
    print("Learning about with blocks")
