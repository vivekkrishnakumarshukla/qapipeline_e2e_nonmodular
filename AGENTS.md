# Codex Enterprise Rules for This Repository

Codex is used as the repository-aware coding brain. Follow these rules for every generation or repair task.

## Non-negotiable Playwright architecture

```text
spec.ts -> pages/<PageName>.ts -> pageObjects/<PageName>.ts
```

- Specs call page methods only.
- Specs do not contain selectors.
- Specs do not import pageObjects.
- Pages do not define locators.
- PageObjects define locators only.
- Reuse existing locators and methods from `artifacts/framework_catalog.json` before creating new ones.
- New locators must be added in `pageObjects/<PageName>.ts` only.
- New reusable actions/assertions must be added in `pages/<PageName>.ts` only.
- Never use `waitForTimeout`.
- Never generate `test.only` or `test.skip` unless specifically instructed by a human.
- Always run `pnpm --filter @qa/sample-framework typecheck` after editing Playwright files.
- Always run `python -m python_agents.phase3_generation.playwright_architecture_validator --repo qa-framework` after generation.

## Locator priority

1. `getByTestId`
2. `getByRole`
3. `getByLabel`
4. `getByPlaceholder`
5. Stable CSS
6. XPath only when no accessible locator exists and it is justified in a comment.

## Cost rule

Do not re-read the full repository when the framework catalog is enough. Use the catalog first, then open only relevant files.
