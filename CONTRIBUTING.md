# Contributing

Contributions should solve a concrete ServiceNow development, administration,
architecture, or consulting task and include enough context for another
practitioner to use the result safely.

## Before proposing a change

- Check existing files and issues for overlap.
- Keep examples scoped, readable, and explicit about supported ServiceNow
  interfaces and assumptions.
- Prefer read-only behavior. Clearly document any operation that changes
  instance data or configuration.
- Do not include credentials, customer information, or proprietary instance
  exports.
- Do not describe a tool as tested on a release or configuration unless that
  testing was actually performed and recorded.

## Validation

For Python changes, run:

```sh
python -m unittest discover -s tests -v
```

For platform scripts, include manual verification steps and state which
ServiceNow APIs, table assumptions, and access level are required. This
repository does not currently have access to a ServiceNow instance for
integration testing.

## Pull requests

Describe the problem, the behavior changed, safety considerations, and the
validation performed. Keep pull requests focused and update the relevant
documentation alongside code changes.
