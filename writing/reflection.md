# Processing Filesystem Trees

## Javier Bejarano

## Re-type the sentence "I adhered to the Allegheny College Honor Code while completing this project."

I adhered to the Allegheny College Honor Code while completing this project.

**IMPORTANT:** If you do not type the required sentence then the course
instructor will not know that you adhered to the Allegheny College Honor Code
while completing the project.

## Program Output

### Use three fenced code blocks to provide output from three different runs of `treeprocessor` for three different directories provided to the `--directory` command

#### Provide the command the output for the run of the `treeprocessor` and the first directory

Command: `poetry run treeprocessor --directory example-dir`

```text

File system traversal tool

Chosen directory: example-dir

Filesystem tree hierarchy

example-dir
├── filefour (11 bytes)
├── fileone (26 bytes)
└── nested-dir
    ├── filethree (12 bytes)
    └── filetwo (29 bytes)

Filesystem tree sizes (in bytes)

C:\Users\Javier\Documents\Computer_Science202_Fullcourse\project_7_Processing_Filesystem_Trees\computer-science-202-algorithm-engineering-pr
oject-7-javito350\treeprocessor\example-dir\filefour: 11 bytes
C:\Users\Javier\Documents\Computer_Science202_Fullcourse\project_7_Processing_Filesystem_Trees\computer-science-202-algorithm-engineering-pr
oject-7-javito350\treeprocessor\example-dir\fileone: 26 bytes
C:\Users\Javier\Documents\Computer_Science202_Fullcourse\project_7_Processing_Filesystem_Trees\computer-science-202-algorithm-engineering-pr
oject-7-javito350\treeprocessor\example-dir\nested-dir\filethree: 12 bytes
C:\Users\Javier\Documents\Computer_Science202_Fullcourse\project_7_Processing_Filesystem_Trees\computer-science-202-algorithm-engineering-pr
oject-7-javito350\treeprocessor\example-dir\nested-dir\filetwo: 29 bytes

Filesystem tree statistics

Minimum file size: 11 bytes
Files with minimum size:
  - C:\Users\Javier\Documents\Computer_Science202_Fullcourse\project_7_Processing_Filesystem_Trees\computer-science-202-algorithm-engineerin
g-project-7-javito350\treeprocessor\example-dir\filefour
Maximum file size: 29 bytes
Files with maximum size:
  - C:\Users\Javier\Documents\Computer_Science202_Fullcourse\project_7_Processing_Filesystem_Trees\computer-science-202-algorithm-engineerin
g-project-7-javito350\treeprocessor\example-dir\nested-dir\filetwo
Average file size: 19.50 bytes
```

#### Provide the command the output for the run of the `treeprocessor` and the second directory

Command: `poetry run treeprocessor --directory C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv`

```text
File system traversal tool

Chosen directory: C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv

Filesystem tree hierarchy

C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv
├── .gitignore (71 bytes)
├── Include
├── Lib
│   └── site-packages
├── pyvenv.cfg (398 bytes)
└── Scripts
    ├── python.exe (254832 bytes)
    └── pythonw.exe (251248 bytes)

Filesystem tree sizes (in bytes)

C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv\.gitignore: 71 bytes
C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv\pyvenv.cfg: 398 bytes        
C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv\Scripts\python.exe: 254832   
bytes
C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv\Scripts\pythonw.exe: 251248  
bytes

Filesystem tree statistics

Minimum file size: 71 bytes
Files with minimum size:
  - C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv\.gitignore
Maximum file size: 254832 bytes
Files with maximum size:
  - C:\Users\Javier\Documents\Computer_Science202_Fullcourse\Project_6_Finding_The_Longest_Common_Subsquence\.venv\Scripts\python.exe       
Average file size: 126637.25 bytes
```

#### Provide the command the output for the run of the `treeprocessor` and the third directory

Command: `poetry run treeprocessor --directory C:/Users/Javier/.vscode/extensions/arrterian.nix-env-selector-1.0.12`

```text
File system traversal tool

Chosen directory: 
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12

Filesystem tree hierarchy

C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12
├── .cljfmt.edn (174 bytes)
├── .markdownlint.jsonc (416 bytes)
├── .vsixmanifest (2479 bytes)
├── CHANGELOG.md (1470 bytes)
├── dist
│   └── index.js (1335604 bytes)
├── LICENSE.txt (1071 bytes)
├── package.json (2637 bytes)
├── README.md (4829 bytes)
└── resources
    ├── donate-wfp.png (15545 bytes)
    ├── icon.png (20044 bytes)
    ├── with-env-demo.gif (1641455 bytes)
    └── without-env-demo.gif (4137724 bytes)

Filesystem tree sizes (in bytes)

C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\.cljfmt.edn
: 174 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\.markdownli
nt.jsonc: 416 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\.vsixmanife
st: 2479 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\CHANGELOG.m
d: 1470 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\dist\index.
js: 1335604 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\LICENSE.txt
: 1071 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\package.jso
n: 2637 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\README.md: 
4829 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\resources\d
onate-wfp.png: 15545 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\resources\i
con.png: 20044 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\resources\w
ith-env-demo.gif: 1641455 bytes
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\resources\w
ithout-env-demo.gif: 4137724 bytes

Filesystem tree statistics

Minimum file size: 174 bytes
Files with minimum size:
  -
C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\.cljfmt.edn
Maximum file size: 4137724 bytes
Files with maximum size:
  - C:\Users\Javier\.vscode\extensions\arrterian.nix-env-selector-1.0.12\resourc
es\without-env-demo.gif
Average file size: 596954.00 bytes
```

## Professional Development

### Are there any differences in the sizes of files across different operating systems?

Yes, file sizes can differ across operating systems due to variations in file system implementations. For example, Windows uses `NTFS`, which may allocate a minimum block size of 4 KB for even the smallest files, while Linux file systems like `ext4` may use smaller block sizes, leading to more efficient storage for small files. Additionally, macOS's `APFS` file system includes metadata for features like snapshots and encryption, which can slightly increase file sizes. For instance, a text file with 100 bytes of content might appear as `4 KB` on `NTFS` but closer to its actual size on `ext4`. These differences highlight the importance of understanding the underlying file system when analyzing file sizes. A list of these differences can help developers better understand how file systems behave across platforms.

### What is challenging about building a hierarchical representation of a filesystem?

Building a hierarchical representation of a filesystem is tricky because there are many special cases to handle. For example, symbolic links can create loops in the directory structure and this can make the program from running forever. Some files or folders might have restricted access, which can cause errors that need to be handled properly. Another challenge is making sure the tree structure is easy to understand, especially when there are many nested folders. For instance, using the rich.tree module to display the tree requires careful formatting to make sure the structure is clear and accurate. A list of potential challenges, such as handling symbolic links and restricted access, can help guide the development process

### Reference one source code function that you implemented and write one paragraph to explain it

```text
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
```

The `build_directory_tree` function is a recursive function that traverses a directory structure and builds a hierarchical tree representation using the `rich.tree` module. It starts at a given `path` and iterates through its contents. If an item is a directory, the function creates a subtree for it and recursively calls itself to process the directory's contents. If an item is a file, it calculates the file's size using the `get_file_size` function and retrieves its full path using the `get_full_path` function. The file is then added to the tree with its size displayed, and its path and size are stored in the `sizes` dictionary. For example, if the directory contains a file named `example.txt` with a size of `1024 bytes`, the function will add an entry like `example.txt` `(1024 bytes)` to the tree. This function ensures that the entire directory structure is accurately represented while collecting metadata about the files, which can later be used for statistical analysis. The final output is a tuple containing the tree representation and the dictionary of file sizes. A list of file paths and their sizes is stored in the sizes dictionary for further analysis

### Take Home Points

This project demonstrated how assignments can be used to test and validate documents effectively. It also highlighted the value of using visualization tools like `rich.tree` to make hierarchical data more accessible and understandable. Additionally, the project emphasized the need for cross-platform compatibility to ensure consistent behavior across different operating systems, like with the dashes, where with my windows system I had to use the `C:/` path instead of `C:\` to avoid errors. Overall, this project reinforced the importance of thorough testing and documentation in software development, as well as the need for clear and user-friendly interfaces when presenting complex data structures.
