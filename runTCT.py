from argparse import ArgumentParser

from truecolortools.strings import langs


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(
        description='See ReadMe on the GitHub page: https://github.com/Askaniy/TrueColorTools#readme'
    )
    #parser.add_argument('-v', '--verbose', '--verbosity', action='count', help='increase level of output verbosity (-v, -vv, etc.)')
    parser.add_argument('-l', '--lang', '--language', type=str, default='en',
                        choices=tuple(langs.values()),
                        help='set startup language, editable in GUI')
    return parser


def main() -> None:
    args = build_parser().parse_args()

    # Import the GUI stack only after parsing, so `--help` stays fast.
    from truecolortools.core import configure_filter_paths
    from truecolortools.main import launch_window

    # AstroColor must search TCT's local filter folders before the GUI starts.
    configure_filter_paths()
    launch_window(args.lang)


if __name__ == '__main__':
    main()
