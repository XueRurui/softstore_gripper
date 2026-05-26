"""Legacy fixed-angle demo for S1 at -35 deg."""

from example_bootstrap import prepare_imports

prepare_imports()

from servo_programs import S1_PIN, run_fixed_angle_demo


if __name__ == "__main__":
    run_fixed_angle_demo([S1_PIN], -35, label="S1 fixed-angle demo")
