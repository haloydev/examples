# Deploying Beszel with Haloy

This is an example of how you can use Haloy to deploy [Beszel](https://beszel.dev/) to multiple servers.

Before deploying the agents, copy `env-example` to `.env` and fill in your Beszel key and agent tokens.

```bash
# deploy dashboard
haloy deploy -c beszel.yaml

# deploy all agents
haloy deploy -c beszel-agent.yaml -a

# deploy specific target
haloy deploy -c beszel-agent.yaml -t hermes
```
