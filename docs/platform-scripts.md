# ServiceNow platform scripts

## Count records in a table

`scripts/background/count_records.js` is a small **Scripts - Background**
example. It uses `GlideAggregate` with `COUNT` and does not modify records.

Before running:

1. Review the script and set `TABLE_NAME` to the intended table.
2. Confirm you have authorization to inspect that table and that the execution
   context is appropriate for the instance.
3. Consider table size and production load. Use your organization's normal
   change approval and testing process.

The output is written to the system log. Background scripts execute with
significant privileges; read-only code can still expose information or consume
resources. This example does not bypass instance access controls intentionally,
but actual behavior depends on execution context and platform configuration.

Validate behavior in a non-production instance before relying on it. No
ServiceNow instance or release compatibility testing is claimed by this
repository.
