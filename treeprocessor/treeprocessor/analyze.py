"""Analyze the results from performing a tree traversal of a filesystem."""

from typing import Dict, List, Tuple


def calculate_file_stats(
    file_sizes: Dict[str, int],
) -> Tuple[int, List[str], int, List[str], float]:
    """Calculate statistics about the sizes of files in a directory.
    
    Args:
        file_sizes (Dict[str, int]): A dictionary mapping file paths to their sizes in bytes.

    Returns:
        Tuple[int, List[str], int, List[str], float]: A tuple containing:
            - Minimum file size
            - List of files with the minimum size
            - Maximum file size
            - List of files with the maximum size
            - Average file size
    """
    # Extract the list of file sizes from the dictionary
    sizes = list(file_sizes.values())
    
    # Calculate the minimum file size
    min_size = min(sizes)
    
    # Calculate the maximum file size
    max_size = max(sizes)
    
    # Calculate the average file size
    avg_size = sum(sizes) / len(sizes)
    
    # Find all files with the minimum size
    min_files = [file for file, size in file_sizes.items() if size == min_size]
    
    # Find all files with the maximum size
    max_files = [file for file, size in file_sizes.items() if size == max_size]
    
    # Return the calculated statistics
    return (min_size, min_files, max_size, max_files, avg_size)
