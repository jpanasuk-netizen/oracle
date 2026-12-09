# Container edits: no sed on CRLF/quoted YAML — edit host-mounted files or docker cp a node -e script

Trigger: needing to edit config/YAML inside a running docker container.
Action: (a) prefer editing the host-mounted source file directly, or (b) `docker cp` in a small `node -e`/python one-liner that does the text transform.
Why: sed inside containers fails on CRLF line endings and quoted YAML values (silently wrong edits); node/python handle quoting and \r robustly.
Rule: never hand-edit quoted/CRLF files with container-side sed — host file or script, always.
