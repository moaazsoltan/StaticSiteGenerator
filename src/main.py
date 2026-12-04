import sys
from copy_directory import copy_static_to_public
from generate_page import generate_pages_recursive


def main() -> None:
    base_path = sys.argv[1] if len(sys.argv) > 1 else "/"

    copy_static_to_public("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", base_path)


if __name__ == "__main__":
    main()