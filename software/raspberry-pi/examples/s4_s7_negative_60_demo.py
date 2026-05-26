"""Legacy fixed-angle demo for S4-S7 at -60 deg."""

from example_bootstrap import prepare_imports

prepare_imports()

from servo_programs import FOUR_FINGER_PINS, run_fixed_angle_demo


if __name__ == "__main__":
    run_fixed_angle_demo(FOUR_FINGER_PINS, -60, label="S4-S7 fixed-angle demo")
