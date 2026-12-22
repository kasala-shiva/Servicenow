# ServiceNow Toolkit

Practical, reviewable utilities and references for ServiceNow developers,
administrators, architects, and technical consultants. The repository is being
initialized; its first tools are deliberately read-only and use only built-in
Python libraries or ServiceNow platform APIs.

## What's here

- **ServiceNow background script:** count records in a selected table with
  `GlideAggregate`.
- **Read-only Table API client:** retrieve records from an instance using
  Python's standard library.
- **Guides:** safe execution notes, local setup, and contribution guidance.

This toolkit is a starting point, not a certified or official ServiceNow
product. Check each tool in a non-production instance and review its behavior
before use.

## Quick start

### Background script

1. Open **System Definition > Scripts - Background** in a suitable instance.
2. Review `scripts/background/count_records.js`.
3. Set `TABLE_NAME` to a table you are authorized to inspect and run the script
   under your organization's normal change and access controls.

The script performs an aggregate count and does not create, update, or delete
records. See [the platform scripts guide](docs/platform-scripts.md).

### Table API client

Requires Python 3.10 or later; there are no third-party packages.

```sh
export SN_INSTANCE_URL="https://your-instance.service-now.com"
export SN_USERNAME="your-user"
export SN_PASSWORD="your-password"
python tools/sn_table.py --table incident --limit 10 --fields number,short_description
```

The client sends a `GET` request only. Credentials are read from environment
variables, not command-line arguments. Avoid putting real credentials in shell
startup files or shared terminals; prefer your organization's approved secret
manager. See [the Table API guide](docs/table-api-client.md).

## Development

Run the standard-library test suite:

```sh
python -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for scope and contribution practices.

## Security and license

Never commit instance credentials, customer data, or exported production
records. Review [SECURITY.md](SECURITY.md) before reporting a vulnerability.

This project is distributed under the [MIT License](LICENSE).
