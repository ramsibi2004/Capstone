import runpy
import os

here = os.path.dirname(__file__)
target = os.path.join(here, "praveen-main", "test_predictions.py")

if not os.path.exists(target):
    raise FileNotFoundError(f"Expected nested script at {target}")

runpy.run_path(target, run_name="__main__")
