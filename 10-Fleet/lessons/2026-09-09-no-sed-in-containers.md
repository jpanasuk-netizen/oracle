# Sed edits fail on CRLF / quoted YAML inside containers
TRIGGER: sed -i one-liners to patch config inside a docker container silently fail or corrupt YAML.
ACTION: Prefer (a) editing host-mounted files directly on the host, or (b) `docker cp` the file out, edit, `node -e` to do precise string surgery, `docker cp` back, restart container.
WHY: CRLF line endings and quoted YAML values break sed match assumptions; silent no-op edits waste a full debug cycle.
RULE: No sed inside containers for YAML — node -e / host-side edit + docker cp is the reliable path.
SUPERSEDED BY: 2026-09-09-no-sed-crlf-in-containers.md
