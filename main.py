from pathlib import Path


PITCH = (
    "Name: One Plank Town\n"
    "Hook: You're the postie in a flooded town, and the only bridge fits under your arm.\n"
    "Core loop: Move the plank or leave it? Cross with your first parcel, "
    "then lift the plank to reach the yellow mailbox or leave it down to "
    "fetch another parcel before the depot floods.\n"
    "Why replay: Each tide chart closes the same crossings in a different order. "
    "If the depot floods first, stash parcels on the far bank; if the mailbox "
    "floods first, carry its parcel straight there. "
    "Replay a chart to match your best delivery count with fewer plank moves."
)


def main() -> None:
    Path("/output/entry.txt").write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
