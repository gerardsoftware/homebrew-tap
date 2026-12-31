cask "gcode" do
  version "0.4.20"
  sha256 "c90cde54a20ca468c26a3f7cc006ca93319c6b6eb9d4efd0fd303db1ed2ac454"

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
