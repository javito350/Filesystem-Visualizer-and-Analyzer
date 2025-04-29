"""Traverse a file system tree."""

from pathlib import Path
from typing import Dict, Tuple, Union

from rich.tree import Tree


def get_file_size(path: Path) -> Tuple[int, str]:
    """Compute the size of a file in bytes."""
    try:
        size = path.stat().st_size
        return (size, "")
    except Exception as e:
        return (0, str(e))


def get_full_path(path: Path) -> str:
    """Get the fully qualified path name for a file."""
    return str(path.resolve())


def build_directory_tree(
    path: Path, tree: Union[Tree, None], sizes: Dict[str, int] = {}
) -> Tuple[Tree, Dict]:
    """Recursively build a tree of the directory structure."""
    if tree is None:
        tree = Tree(str(path))

    for item in path.iterdir():
        if item.is_dir():
            subtree = tree.add(str(item.name))
            build_directory_tree(item, subtree, sizes)
        else:
            file_size, _ = get_file_size(item)
            full_path = get_full_path(item)
            sizes[full_path] = file_size
            tree.add(f"{item.name} ({file_size} bytes)")

    # return a tuple containing the tree and the dictionary of file sizes
    return (tree, sizes)
