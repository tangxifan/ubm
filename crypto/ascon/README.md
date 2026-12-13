<!-- SPDX-License-Identifier: Apache-2.0
     Copyright 2026 The Weft Authors -->
# ascon

Ascon permutation (6, 8 or 12 rounds), the core of Ascon-AEAD and Ascon-Hash, one round per clock.

Written for this benchmark suite, not copied from another project (the Secworks `ascon` core states that it does not work). License: `MIT`; the timing constraints and the documentation are under the Apache License 2.0.

Top module: `ascon_p`. The manifest is `design.json` (see `openspec/specs/design-directory/spec.md`); `docs/CONTEXT.md` says how to verify the design; `CHECKSUMS.sha256` holds the SHA-256 of every file.
