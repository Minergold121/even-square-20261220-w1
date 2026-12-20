"""Sum the squares of the even integers on one line.

The grader mounts the test at /input/<id>.in (MAKEFUN_INPUT_DIR when run
locally) and reads the answer from /output/<id>.out. Parity is read from
each token's last digit, so odd integers -- however many digits they have --
are never converted; even ones go through Python's exact int() and are
squared exactly, at any size.
"""

import os


def solve(data):
    total = 0
    parse = int  # local binding: up to 250k even tokens to convert
    for token in data.split():
        # ASCII digits: '0' is 48, so the last byte's low bit is the
        # digit's parity, which is the integer's parity (sign aside).
        if not token[-1] & 1:
            value = parse(token)
            total += value * value
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(in_dir))
    inputs = [name for name in names if name.endswith(".in")] or names[:1]
    os.makedirs(out_dir, exist_ok=True)
    for name in inputs:
        with open(os.path.join(in_dir, name), "rb") as handle:
            answer = solve(handle.read())
        stem = name[:-3] if name.endswith(".in") else name
        with open(os.path.join(out_dir, stem + ".out"), "w") as handle:
            handle.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
