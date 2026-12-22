# Read-only Table API client

`tools/sn_table.py` makes a bounded `GET` request to the ServiceNow Table API
and prints the returned JSON records. It uses Python's standard library and
does not create, update, or delete records.

## Requirements

- Python 3.10 or later
- A ServiceNow instance and user authorized to read the requested table
- Network access to the instance's HTTPS endpoint

## Configure

Set these environment variables in the current terminal using your
organization's approved credential handling:

```sh
export SN_INSTANCE_URL="https://your-instance.service-now.com"
export SN_USERNAME="your-user"
export SN_PASSWORD="your-password"
```

On PowerShell, use `$env:SN_INSTANCE_URL`, `$env:SN_USERNAME`, and
`$env:SN_PASSWORD`. Do not put credentials in command-line arguments, source
control, shared shell profiles, or logs. Unset the variables when finished.

## Examples

Retrieve up to 10 incidents, selecting only two fields:

```sh
python tools/sn_table.py --table incident --limit 10 --fields number,short_description
```

Pass a ServiceNow encoded query (quote it to keep shell metacharacters intact):

```sh
python tools/sn_table.py --table incident --query 'active=true^priority=1' --limit 20
```

`--limit` is restricted to 1–1000. The optional `--fields` list limits the
fields requested. The `--query` value is sent to ServiceNow as an encoded
query; use only queries you understand and are authorized to run.

## Safety and errors

The client requires an HTTPS base URL and verifies TLS certificates using the
system defaults. It does not retry or follow redirects, and it does not print
the credential header. The JSON result is written to standard output and may
contain sensitive data, so handle terminal output and redirected files
accordingly. HTTP failures are reported without dumping the response body,
which can contain instance data.

This is a minimal example, not a replacement for a production integration
client. It has not been tested against a live ServiceNow instance.
