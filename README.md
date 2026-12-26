# provefix-playground

`parcelkit` is a small shipping library written for one purpose: it has planted bugs, so that
[Provefix](https://github.com/DhavalXHub/provefix) has something real to fix.

Every issue with the label `planted` was written by the owner of this repository about a bug that was put here on purpose.
Do not use this code to ship parcels.

Run the Python tests with `uv run pytest`. Three small JavaScript packages in `packages/` have planted bugs too, one for each
test runner that Provefix supports: `stamps` uses Vitest, `routes` uses Node's own runner and `invoices` uses Jest.

All rights reserved.
