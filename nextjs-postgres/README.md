# Next.js with PostgreSQL Haloy Example App

See [https://haloy.dev/docs/nextjs-postgres](https://haloy.dev/docs/nextjs-postgres) for the full guide.

## Run local postgres for development

```bash
docker run --name postgres-dev \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=todo_app \
  -p 5432:5432 \
  -d postgres:18
```

## Deploy

```bash
# Deploy the database
haloy deploy -t postgres

# Push the schema through a Haloy tunnel
haloy tunnel --port 5432 -t postgres
# In another terminal:
pnpm db:push

# Deploy the application
haloy deploy -t nextjs-postgres
```
