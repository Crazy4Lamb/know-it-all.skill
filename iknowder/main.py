"""Command-line entry point."""
import argparse
import json
from . import IknoWder


def main(argv=None):
    parser = argparse.ArgumentParser(description='IknoWder: Playfully Opt Out')
    parser.add_argument('text', nargs='?', default='')
    parser.add_argument('--seed', type=int)
    parser.add_argument('--json', action='store_true', dest='as_json')
    parser.add_argument('--mode', choices=['buddha', 'slacker', 'deadpan'], default='buddha')
    args = parser.parse_args(argv)
    try:
        bot = IknoWder(mode=args.mode, seed=args.seed)
        reply = bot.say(args.text)
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    if args.as_json:
        print(json.dumps(dict(bot.explain(args.text), input=args.text, reply=reply), ensure_ascii=False))
    else:
        print(reply)


if __name__ == '__main__':
    main()
