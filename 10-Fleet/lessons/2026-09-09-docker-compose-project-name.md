# Docker compose project-name mismatch = network pool collision
TRIGGER: `docker compose up` on deer-flow fails with network create/pool-overlap errors.
ACTION: Use the stack's original project name: `docker compose -p deer-flow-dev up -d` (check existing network names with `docker network ls` to pick it).
WHY: A different implicit project name (-p or directory name) creates a second compose network that collides with the existing subnet in Docker's address pool.
RULE: Before compose up on an existing stack, match the original -p project name; verify via docker network ls.
SUPERSEDED BY: 2026-09-09-docker-compose-project-name.md
