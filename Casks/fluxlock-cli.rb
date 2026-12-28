cask "fluxlock-cli" do
  arch arm: "aarch64", intel: "x86_64"

  version "2.8.3"

  on_macos do
    sha256 arm:   "022b7b97fb064ec38f5bdd11b3447fc9d18c6cddfd3683f97fdabd3e16004a89",
           intel: "dc89f732f5bf4b5477c8f0a47f322620be95067884c8327baba5b1a4f8b9e3a3"

    url "https://github.com/Tiemtore-dev/fluxlock-releases/releases/download/v#{version}/FluXlock-cli_#{version}_#{arch}-apple-darwin.zip"
  end
  on_linux do
    sha256 "1705d1d95735e4dc07b6a70536bfc6435585680e6589915dab820cfde812c67a"

    url "https://github.com/Tiemtore-dev/fluxlock-releases/releases/download/v#{version}/FluXlock-cli_#{version}_x86_64-unknown-linux-gnu.zip"
    depends_on arch: :x86_64
  end

  name "FluXlock CLI"
  desc "Command-line interface for the FluXlock vault"
  homepage "https://github.com/Tiemtore-dev/fluxlock-releases"

  # The upstream updater only replaces executables named fluxlock or fl.
  rename "fluxlock", "fluxlock-homebrew"
  binary "fluxlock-homebrew", target: "fluxlock"
  binary "fluxlock-homebrew", target: "fl"

  caveats "Update this installation with brew upgrade --cask fluxlock-cli."
end
