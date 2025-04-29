"""Analyze the results from performing a tree traversal of a filesystem."""

from typing import Dict, List, Tuple


def calculate_file_stats(
    file_sizes: Dict[str, int],
) -> Tuple[int, List[str], int, List[str], float]:
    """Calculate statistics about the sizes of files in a directory."""
    sizes = list(file_sizes.values())
    min_size = min(sizes)
    max_size = max(sizes)
    avg_size = sum(sizes) / len(sizes)
    min_files = [file for file, size in file_sizes.items() if size == min_size]
    max_files = [file for file, size in file_sizes.items() if size == max_size]
    return (min_size, min_files, max_size, max_files, avg_size)
