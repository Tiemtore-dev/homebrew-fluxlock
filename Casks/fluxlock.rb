cask "fluxlock" do
  arch arm: "aarch64", intel: "x64"

  version "2.8.3"
  sha256 arm:   "ffb2bf694b14acfbe08e31c1aa84e5e1d174fdf6c31adb98a1206bda0ebacc69",
         intel: "51cd16e1aebda838555649b12805018bc2e9807d59431dfd27e078e0241367fa"

  url "https://github.com/Tiemtore-dev/fluxlock-releases/releases/download/v#{version}/FluXlock_#{version}_#{arch}.dmg"
  name "FluXlock"
  desc "Local password and secrets vault"
  homepage "https://github.com/Tiemtore-dev/fluxlock-releases"

  auto_updates true
  depends_on :macos

  app "FluXlock.app"

  uninstall quit: "com.fluxlock.app"
end
