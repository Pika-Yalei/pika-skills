"""Calculate matching top and left margins in the final visible frame."""

import argparse
import json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int)
    parser.add_argument("height", type=int)
    parser.add_argument("--crop", type=int, nargs=4, metavar=("X", "Y", "W", "H"))
    parser.add_argument("--ink", type=int, nargs=2, metavar=("LEFT", "TOP"),
                        help="Measured leftmost and topmost ink in source pixels")
    args = parser.parse_args()
    x, y, w, h = args.crop or (0, 0, args.width, args.height)
    if (min(x, y) < 0 or min(w, h) < 1 or
            x + w > args.width or y + h > args.height):
        parser.error("The crop must be nonempty and within the source image.")

    short_side = min(w, h)
    margin = round(short_side * 0.04)
    result = {
        "margin_px": margin,
        "target_ink_xy": [x + margin, y + margin],
        "ink_height_px": max(1, round(short_side * 0.03)),
    }
    if args.ink is not None:
        left, top = args.ink[0] - x, args.ink[1] - y
        matches = (0 <= left < w and 0 <= top < h and abs(left - top) <= 1)
        result.update(
            actual_margins_px={"left": left, "top": top},
            equal_within_1px=matches,
            shift_to_target_px=[margin - left, margin - top],
        )
    print(json.dumps(result))
    if args.ink is not None and not result["equal_within_1px"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
