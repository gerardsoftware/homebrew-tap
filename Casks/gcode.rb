cask "gcode" do
  version "0.4.4"
  sha256 "9f31b4f7079eced0f15ee8962d9984abb527280d5cee9e4e24d13ccc8ef9a508"

  url "https://github.com/gerardsoftware/gcode/releases/download/v#{version}/G-Code-#{version}-arm64.dmg"
  name "G Code"
  desc "Desktop workspace for coding agents"
  homepage "https://github.com/gerardsoftware/gcode"

  livecheck do
    url :url
    strategy :github_latest
  end

  auto_updates true
  depends_on arch: :arm64
  depends_on :macos

  app "G Code.app"

  caveats "The publisher’s current macOS build is unsigned. macOS may block it on first launch."
end
