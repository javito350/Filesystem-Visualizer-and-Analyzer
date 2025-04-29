"""Traverse a file system tree."""

from pathlib import Path
from typing import Dict, Tuple, Union

from rich.tree import Tree


def get_file_size(path: Path) -> Tuple[int, str]:
    """Compute the size of a file in bytes.
    
    Args:
        path (Path): The path to the file.

    Returns:
        Tuple[int, str]: A tuple containing the file size in bytes and an error message (if any).
    """
    try:
        # Get the size of the file in bytes
        size = path.stat().st_size
        return (size, "")
    except Exception as e:
        # Return 0 and the error message if an exception occurs
        return (0, str(e))


def get_full_path(path: Path) -> str:
    """Get the fully qualified path name for a file.
    
    Args:
        path (Path): The path to the file.

    Returns:
        str: The fully qualified path name as a string.
    """
    # Resolve the path to its absolute form
    return str(path.resolve())


def build_directory_tree(
    path: Path, tree: Union[Tree, None], sizes: Dict[str, int] = {}
) -> Tuple[Tree, Dict]:
    """Recursively build a tree of the directory structure.
    
    Args:
        path (Path): The starting directory path.
        tree (Union[Tree, None]): The current tree structure (None for the root).
        sizes (Dict[str, int]): A dictionary to store file paths and their sizes.

    Returns:
        Tuple[Tree, Dict]: A tuple containing the tree representation and the dictionary of file sizes.
    """
    # Initialize the tree if it is None (root of the directory structure)
    if tree is None:
        tree = Tree(str(path))

    # Iterate through all items in the directory
    for item in path.iterdir():
        if item.is_dir():
            # If the item is a directory, create a subtree and recurse
            subtree = tree.add(str(item.name))
            build_directory_tree(item, subtree, sizes)
        else:
            # If the item is a file, get its size and full path
            file_size, _ = get_file_size(item)
            full_path = get_full_path(item)
            # Add the file size to the dictionary
            sizes[full_path] = file_size
            # Add the file to the tree with its size
            tree.add(f"{item.name} ({file_size} bytes)")

    # Return the tree and the dictionary of file sizes
    return (tree, sizes)
