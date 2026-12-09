# $HOME expansion leaks Windows PATH into WSL bash -c
TRIGGER: `wsl bash -c "... $HOME/..."` or other $VAR in a command string executed from Windows.
ACTION: Expand/interpolate the full absolute path on the host side (e.g. /mnt/c/Users/jpana/...) — never rely on $HOME inside the wsl string.
WHY: MSYS/git-bash expands $HOME to the WINDOWS path (C:\Users\jpana), which leaks a broken Windows-style path into the WSL command.
RULE: In wsl/git-bash cross-boundary commands, use absolute POSIX paths; treat $HOME/$VARS as host-expanded hazards.
SUPERSEDED BY: 2026-09-09-wsl-no-home-expansion.md
