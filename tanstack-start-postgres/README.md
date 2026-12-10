# TanStack Start with PostgreSQL Haloy Example App

See [https://haloy.dev/docs/tanstack-start-postgres](https://haloy.dev/docs/tanstack-start-postgres) for the full guide.

## Run local postgres for development

```bash
docker run --name postgres-dev \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=todo_app \
  -p 5432:5432 \
  -d postgres:18
```

