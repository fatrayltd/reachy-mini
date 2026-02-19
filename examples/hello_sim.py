"""
Basic example: connect to the Reachy Mini simulation, move the head and wiggle antennas.

Before running, start the simulation daemon in a separate terminal:
    mjpython -m reachy_mini.daemon.app.main --sim
"""

from reachy_mini import ReachyMini
from reachy_mini.utils import create_head_pose


def main():
    with ReachyMini(use_sim=True, media_backend="default_no_video") as mini:
        print("Connected to simulation!")

        print("Looking up with a tilt...")
        mini.goto_target(
            head=create_head_pose(z=20, roll=10, mm=True, degrees=True),
            duration=1.0,
        )

        print("Wiggling antennas...")
        mini.goto_target(antennas=[0.6, -0.6], duration=0.3)
        mini.goto_target(antennas=[-0.6, 0.6], duration=0.3)

        print("Returning to rest...")
        mini.goto_target(
            head=create_head_pose(),
            antennas=[0, 0],
            duration=1.0,
        )

        print("Done!")


if __name__ == "__main__":
    main()
