# SPDX-License-Identifier: MPL-2.0
# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

"""Select the current Gradle distribution even when older ZIPs are still present."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_VERSION = next(line.split("=", 1)[1] for line in (ROOT / "gradle.properties").read_text().splitlines()
                      if line.startswith("version="))


def plugin_zip(module, api_version):
    directory = ROOT / "adapters" / module / "build" / api_version / "distributions"
    artifact = directory / f"sharddeck-homoglyph-{module}-{PLUGIN_VERSION}-{api_version}.zip"
    if not artifact.is_file():
        raise FileNotFoundError(f"Build the exact plugin package first: {artifact}")
    return artifact
