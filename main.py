import argparse 
def main():
    parser =argparse.ArgumentParser(
        description="Python based git clone"
    )
    subparsers = parser.add_subparsers(
        dest="command",
        help="available commands"
    )

    init_parser = subparsers.add_parser("init", help="initialize a new repository")
    args = parser.parse_args()


main()