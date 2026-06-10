# Enterprise Licensing and Cost Enablement

This solution does not hide licensed software behind alternatives. Use official enterprise tools and enable them through secrets.

## Docker

- Use Docker Desktop only if your company licensing permits it.
- Larger commercial organizations generally need a paid Docker subscription for Docker Desktop.
- In CI or Kubernetes, use your enterprise-approved Docker runtime and registry governance.

Enable:

```bash
docker login
```

## Codex CLI / OpenAI

Enable:

```bash
codex login
# or configure API key through enterprise-approved secret manager
export OPENAI_API_KEY=...
codex doctor
```

Cost controls:

- `MAX_CODEX_INVOCATIONS_PER_FEATURE`
- Focused prompts using `framework_catalog.json`
- No LLM for validators and execution

## Anthropic / Direct API

Enable only if using Anthropic for structured output:

```bash
export ANTHROPIC_API_KEY=...
```

## BrowserStack

Enable:

```bash
export BROWSERSTACK_USERNAME=...
export BROWSERSTACK_ACCESS_KEY=...
```

Usage control:
- Run locally for PRs.
- Use BrowserStack only for nightly smoke/cross-browser coverage.

## Percy

Enable:

```bash
export PERCY_TOKEN=...
```

## Snyk

Enable:

```bash
export SNYK_TOKEN=...
```

## Jira/Confluence

Enable:

```bash
export JIRA_URL=...
export JIRA_USERNAME=...
export JIRA_API_TOKEN=...
export CONFLUENCE_URL=...
```

## Slack

Enable:

```bash
export SLACK_BOT_TOKEN=...
export SLACK_CHANNEL=#qa-pipeline
```
