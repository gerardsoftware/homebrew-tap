cask "gcode" do
  version "0.4.3"
  sha256 "2490f9832d52f3db3f63654ffd2d8fdb4890834f1981c3c7d177ff7035da720a"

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
