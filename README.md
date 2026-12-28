# Plymouth-Creator
A tool using PySide6 (Qt 6) and Python to create your own plymouth boot animations from an .mp4 video or single .png files with a GUI.


## What does this tool do:
With the help of this tool, everybody can create their own plymouth boot animations with just a few clicks.
You can use an existing .mp4 video or even single .png files to create your own customized boot animation for linux.
When you're done, you can apply it on your own computer, or you can share it with the community.

## Dependencies:
- python-3 (3.14+)
- uv
- PySide6 (installed automatically by `uv sync` / `uv run`)
- ffmpeg


## How to run:
Download the .zip or the .tar.gz file with the source code from the [releases section](https://github.com/Techcrafter/Plymouth-Creator/releases) and extract it.
On Debian based systems, open the file "RUN ME.sh" in terminal to install the needed dependencies. Alternatively, install the dependencies manually from [#dependencies](#dependencies).
The script will install the needed packages, so you'll eventually need to enter your sudo password.
You can also run the app directly with `uv run plymouth-creator`, or `uv run python plymouth-creator.py`.
Afterwards, the script will launch the GUI, which is self explanatory.

## Screenshot:
![screenshot1](https://raw.githubusercontent.com/Techcrafter/Plymouth-Creator/master/SCREENSHOTS/screenshot1.png)

## If you need help:
[Visit my Discord server](https://discord.gg/urxKEzf)
