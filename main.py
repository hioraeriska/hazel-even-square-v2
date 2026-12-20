import os


def solve(data):
    total = 0
    even_last_digits = b"02468"
    parse = int
    for token in data.split():
        if token and token[-1] in even_last_digits:
            value = parse(token)
            total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(solve(data)).encode() + b"\n"
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(answer)


if __name__ == "__main__":
    main()
