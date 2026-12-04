import os
import shutil


def copy_with_logging(src, dst):
    print(f"Copying file: {src} -> {dst}")
    shutil.copy2(src, dst)


def copy_static_to_public(source_dir, dest_dir):
    if os.path.exists(dest_dir):
        print(f"Cleaning destination directory: {dest_dir}")
        shutil.rmtree(dest_dir)

    shutil.copytree(source_dir, dest_dir, copy_function=copy_with_logging)


if __name__ == "__main__":
    copy_static_to_public("static", "public")