#!/usr/bin/env python3
"""Update this tap from the latest stable FluXlock release."""

import argparse
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen


REPOSITORY = "Tiemtore-dev/fluxlock-releases"
DOWNLOAD = f"https://github.com/{REPOSITORY}/releases/download"
API = f"https://api.github.com/repos/{REPOSITORY}/releases/latest"
ROOT = Path(__file__).resolve().parents[1]


def build_casks(release):
    tag = release["tag_name"]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag) or release["draft"] or release["prerelease"]:
        raise ValueError("A stable published release is required.")
    version = tag[1:]
    assets = {asset["name"]: asset for asset in release["assets"]}

    def checksum(name):
        asset = assets.get(name, {})
        digest = asset.get("digest") or ""
        if (
            not re.fullmatch(r"sha256:[a-f0-9]{64}", digest)
            or asset.get("state") != "uploaded"
            or asset.get("size", 0) <= 0
            or asset.get("browser_download_url") != f"{DOWNLOAD}/{tag}/{name}"
        ):
            raise ValueError(f"Missing official asset or SHA-256: {name}")
        return digest.removeprefix("sha256:")

    gui_arm = checksum(f"FluXlock_{version}_aarch64.dmg")
    gui_intel = checksum(f"FluXlock_{version}_x64.dmg")
    cli_arm = checksum(f"FluXlock-cli_{version}_aarch64-apple-darwin.zip")
    cli_intel = checksum(f"FluXlock-cli_{version}_x86_64-apple-darwin.zip")
    cli_linux = checksum(f"FluXlock-cli_{version}_x86_64-unknown-linux-gnu.zip")

    desktop = f'''cask "fluxlock" do
  arch arm: "aarch64", intel: "x64"

  version "{version}"
  sha256 arm:   "{gui_arm}",
         intel: "{gui_intel}"

  url "{DOWNLOAD}/v#{{version}}/FluXlock_#{{version}}_#{{arch}}.dmg"
  name "FluXlock"
  desc "Local password and secrets vault"
  homepage "https://github.com/{REPOSITORY}"

  auto_updates true
  depends_on :macos

  app "FluXlock.app"

  uninstall quit: "com.fluxlock.app"
end
'''
    cli = f'''cask "fluxlock-cli" do
  arch arm: "aarch64", intel: "x86_64"

  version "{version}"

  on_macos do
    sha256 arm:   "{cli_arm}",
           intel: "{cli_intel}"

    url "{DOWNLOAD}/v#{{version}}/FluXlock-cli_#{{version}}_#{{arch}}-apple-darwin.zip"
  end
  on_linux do
    sha256 "{cli_linux}"

    url "{DOWNLOAD}/v#{{version}}/FluXlock-cli_#{{version}}_x86_64-unknown-linux-gnu.zip"
    depends_on arch: :x86_64
  end

  name "FluXlock CLI"
  desc "Command-line interface for the FluXlock vault"
  homepage "https://github.com/{REPOSITORY}"

  # The upstream updater only replaces executables named fluxlock or fl.
  rename "fluxlock", "fluxlock-homebrew"
  binary "fluxlock-homebrew", target: "fluxlock"
  binary "fluxlock-homebrew", target: "fl"

  caveats "Update this installation with brew upgrade --cask fluxlock-cli."
end
'''
    return version, {"fluxlock.rb": desktop, "fluxlock-cli.rb": cli}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the casks differ from the latest release")
    args = parser.parse_args()
    try:
        request = Request(API, headers={"Accept": "application/vnd.github+json", "User-Agent": "FluXlock-Homebrew"})
        with urlopen(request, timeout=20) as response:
            version, definitions = build_casks(json.load(response))
        changed = []
        for name, contents in definitions.items():
            path = ROOT / "Casks" / name
            current = path.read_text(encoding="utf-8") if path.exists() else ""
            previous = re.search(r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"$', current, re.MULTILINE)
            if previous and tuple(map(int, previous[1].split("."))) > tuple(map(int, version.split("."))):
                raise ValueError(f"Refusing to downgrade {name} from {previous[1]} to {version}.")
            if current != contents:
                changed.append((path, contents))
        if args.check and changed:
            raise ValueError(f"Tap differs from published FluXlock {version}.")
        for path, contents in changed:
            path.parent.mkdir(exist_ok=True)
            path.write_text(contents, encoding="utf-8")
            print(f"{path.name}: {version}")
        if not changed:
            print(f"Both casks already match FluXlock {version}.")
    except (KeyError, OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
