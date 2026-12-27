# Entry: My Bloody Valentine -- Only Shimmer, detailing the detuned-guitar/phase-shift that creates the shimmer.
import os


def main():
    os.makedirs("/output", exist_ok=True)
    line = 'My Bloody Valentine -- Only Shimmer: after months of looping I realized it is just one chord on detuned guitars through a tremolo bar — every shimmer pulling me back is layers slowly drifting apart.'
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
