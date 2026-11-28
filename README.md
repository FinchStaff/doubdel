# DOUBDEL
DOUBDEL (Double Delete) is a python CLI tool that removes duplicate files from a directory by either moving them out, or deleting them

## How it works
It produces a hash of each file in a directory, if the same hash is produced from a file, it is then seperated or deleted

## Usage
```doubdel [--delete] [-h, --help] source destination```

## How to install
Install using pipx
```bash
    git clone https://github/FinchStaff/doubdel.git
    cd doubdel
    pipx install .
```
this should install it on Linux at least, never tested on Windows

## Does this work
I don't know, you ask me I made this tool in like 4 hours because I was bored so I have no idea if this is functional at all, just thought it would be fun to shove on github