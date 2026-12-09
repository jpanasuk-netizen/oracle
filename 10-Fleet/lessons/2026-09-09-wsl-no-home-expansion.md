# WSL: no $HOME / env expansion inside `wsl bash -c` strings

Trigger: running commands via `wsl bash -c "..."` from Windows host.
Action: use absolute /home/<user>/... paths inside the bash -c string; never rely on $HOME or Windows-inherited env vars.
Why: $HOME and other vars leak the Windows-side PATH/values into the WSL context and silently break commands. Absolute paths are deterministic.
Rule: in wsl bash -c strings, every path is a full absolute Linux path — no variable expansion.
