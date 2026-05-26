"""Legacy fixed-angle demo for S2/S3 at -90 deg."""

from example_bootstrap import prepare_imports

prepare_imports()

from servo_programs import DUAL_SERVO_PINS, run_fixed_angle_demo


if __name__ == "__main__":
    run_fixed_angle_demo(DUAL_SERVO_PINS, -90, label="S2/S3 fixed-angle demo")
