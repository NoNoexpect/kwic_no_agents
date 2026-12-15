import argparse
from pathlib import Path

from core import Kernel
from extension.inputs import file_input, socket_input
from extension.outputs import file_output
from extension.transforms import alphabetical, rotations


def main():
    parser = argparse.ArgumentParser(description="KWIC index generator")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("-i", "--input", type=Path)
    source.add_argument("--port", type=int, help="TCP port (0 for automatic)")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()

    if args.input is not None:
        reader = file_input(args.input)
    else:
        if not 0 <= args.port <= 65535:
            parser.error("port must be between 0 and 65535")
        reader = socket_input(args.host, args.port)

    kernel = Kernel()
    for step in (reader, rotations, alphabetical, file_output(args.output)):
        kernel.mount(step)
    try:
        kernel.run()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
