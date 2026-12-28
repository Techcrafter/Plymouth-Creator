#!/bin/bash

echo Please enter your sudo password if you are prompted to do so!

echo Installing system dependencies using apt...
if command -v apt >/dev/null 2>&1; then
    sudo apt install python3 ffmpeg
fi

echo Installing Python dependencies with uv...
uv sync

echo Running program...
uv run plymouth-creator
echo Done!

echo Have a nice day!
