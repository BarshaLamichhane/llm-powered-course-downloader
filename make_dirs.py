### This is for debugging purposes only. It creates the necessary directories for the pre-recorded data.

import os

def make_dirs(base_path, sub_dirs):
    for sub_dir in sub_dirs:
        os.makedirs(os.path.join(base_path, sub_dir), exist_ok=True)
make_dirs("Pre-recorded_A1", ["L-1", "L-2", "L-3", "L-4", "L-5", "L-6", "L-7", "L-8", "L-9", "L-10",
                              "L-11", "L-12", "L-13", "L-14", "L-15", "L-16", "L-17", "L-18", "L-19", "L-20",
                              "L-21", "L-22", "L-23", "L-24", "L-25", "L-26", "L-27", "L-28", "L-29", "L-30",
                              "L-31", "L-32", "L-33", "L-34", "L-35", "L-36", "L-37"])