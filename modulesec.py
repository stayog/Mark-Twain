import random
import time

errors = [
    "Segmentation fault at 0x00AF34",
    "Fatal: Memory leak detected in module core.sys",
    "Error 502: Gateway not responding",
    "AssertionError: Something went very, very wrong",
    "System panic: Kernel melted!"
]

def fake_error():
    return random.choice(errors)

if __name__ == "__main__":
    for i in range(10):
        print(f"[{time.strftime('%H:%M:%S')}] {fake_error()}")
        time.sleep(0.5)
