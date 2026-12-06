from pathlib import Path


PITCH = (
    "Name: One Plank Town\n"
    "Hook: You're the postie in a flooded town, and the only bridge fits under your arm.\n"
    "Core loop: Grab a parcel, slap your plank across a canal, and cross. "
    "Pull it up to reach the yellow mailbox, or leave it down to sprint back "
    "for a second parcel before the tide cuts off the depot.\n"
    "Why replay: New mailbox clusters, parcel loads, and tide timings turn "
    "yesterday's shortcut into today's dead end. Retry the same shift to beat "
    "your delivery count with fewer plank moves."
)


def main() -> None:
    Path("/output/entry.txt").write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
