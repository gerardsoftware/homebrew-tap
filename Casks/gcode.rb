cask "gcode" do
  version "0.4.9"
  sha256 "9a5c85cd3fb99a43f5a26a1394e64d5f0cc2c8b0a308803f8a3575b83b8bf603"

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
