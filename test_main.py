"""Test script for main.py."""

import sys
import os
import subprocess

sys.path.insert(0, os.path.dirname(__file__))

# Test 1: Run main.py with default dataset (no args)
print("="*60)
print("TEST 1: Main program with default dataset")
print("="*60)
result = subprocess.run([sys.executable, "src/main.py"], capture_output=True, text=True, cwd="C:\\Users\\javai\\Desktop\\lab9")
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)

# Test 2: Run main.py with piped input
print("\n" + "="*60)
print("TEST 2: Main program with piped input")
print("="*60)
result = subprocess.run([sys.executable, "src/main.py"], input="10 20 30 40 50\n", capture_output=True, text=True, cwd="C:\\Users\\javai\\Desktop\\lab9")
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)
print("Return code:", result.returncode)