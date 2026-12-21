cask "gcode" do
  version "0.4.11"
  sha256 "fc60af4320abde71652ec4833d5f418aca699770dc934a661ae435c78fd85d35"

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
