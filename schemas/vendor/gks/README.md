# Vendored GA4GH GKS JSON schemas

Pinned copies of the GA4GH GKS JSON schemas that the practice-variant bundles are validated
against (`scripts/validate_bundles.py`), so CI does not depend on a sibling checkout.

Copied from a checkout of https://github.com/ga4gh/va-spec at tag `1.1.0` (commit `d9da20ca3c1a8fd20044bf45cc921ea38198b05f`),
folder `schema/`, following its submodule symlinks:

| Folder | Schema version | From |
|---|---|---|
| `va-spec/json` | va-spec 1.1.0 | va-spec |
| `cat-vrs/json` | cat-vrs 1.1.1 | submodule `cat-vrs` (`7954c96c05d74c528f555dbeb72f2a5fa19ee498`) |
| `vrs/json` | vrs 2.1.1 | submodule `cat-vrs/vrs` (`8e2bcd3fab401e0f55518d5590fa7c757868ae78`) |
| `gkm-core/json` | gkm-core 1.3.0 | submodule `cat-vrs/vrs/gkm-core` (`b5513320c2c67190f70b99695f21fb7269b0cf96`) |

Licence: Apache-2.0 (GA4GH). Do not edit these files. To update, copy the same folders from a new
va-spec tag with `cp -RL` (the folders are symlinks into submodules) and change this table.
