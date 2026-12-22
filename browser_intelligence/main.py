import argparse
from hisn_browser_intelligence.registry import (
    browsers, search, by_engine, by_platform, validate
)
from hisn_browser_intelligence.analyzer import detect_user_agent

def main():
    parser = argparse.ArgumentParser(
        description="HISN Browser Intelligence"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    commands.add_parser("list")

    p = commands.add_parser("search")
    p.add_argument("query")

    p = commands.add_parser("engine")
    p.add_argument("name")

    p = commands.add_parser("platform")
    p.add_argument("name")

    p = commands.add_parser("detect")
    p.add_argument("user_agent")

    args = parser.parse_args()
    validate()

    if args.command == "list":
        results = browsers()
    elif args.command == "search":
        results = search(args.query)
    elif args.command == "engine":
        results = by_engine(args.name)
    elif args.command == "platform":
        results = by_platform(args.name)
    else:
        print(detect_user_agent(args.user_agent))
        return

    for item in results:
        print(
            item["name"],
            "| Engine:", item["engine"],
            "| Platforms:", ", ".join(item["platforms"])
        )

if __name__ == "__main__":
    main()
