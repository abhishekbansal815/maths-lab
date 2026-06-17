import os
import sys


def check_environment():
    print("--- Environment Verification ---")
    print(f"Python Executable Path: {sys.executable}")
    print(f"Python Version: {sys.version}")
    print(f"Current Working Directory: {os.getcwd()}")

    # Jaan-bujhkar ek unused variable banaya hai linter test karne ke liye
    # unused_var = "Kya Ruff mujhe pakad payega?"

    print("\n[SUCCESS] Sab kuch sahi chal raha hai, Abhishek bhai! 🚀")


if __name__ == "__main__":
    check_environment()
