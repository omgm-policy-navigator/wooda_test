# Infra

This folder owns future local and deployment infrastructure such as Docker, database bootstrap, migration runtime wiring, and service configuration examples.

No full infrastructure runtime has been initialized yet. Add files here only when the infra implementation phase begins.

## PostgreSQL Bootstrap

`postgres/init/001-enable-pgvector.sql` enables the pgvector extension and must run before migrations create vector columns.