#!/bin/bash

path="$(cd "$(dirname "$0")" && pwd)/meow.py"
a_line="alias meow='python $path meow'"

if ! grep -qF "alias meow=" ~/.bashrc 2>/dev/null; then
    echo "$a_line" >> ~/.bashrc
fi

source ~/.bashrc