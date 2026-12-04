from textnode import TextNode, TextType
from copy_directory import copy_static_to_public
from generate_page import generate_page, generate_pages_recursive

def main() -> None:
    node = TextNode("This is a text node", TextType.BOLD, "https://www.boot.dev")
    print(node)

    copy_static_to_public("static", "public")

    generate_pages_recursive("content","template.html", "public/")

main()