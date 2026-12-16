class Agentsrc < Formula
  desc "Sync agent skills and MCP servers across coding tools"
  homepage "https://github.com/gerardsoftware/agentsrc"
  version "0.9.0"
  license "AGPL-3.0-only"

  on_macos do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.0/agentsrc-v0.9.0-macos-arm64.tar.gz"
      sha256 "9579ae3e55c18dabc0500ebea0557da767c1ce5709253abebf827f6d6f624630"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.0/agentsrc-v0.9.0-macos-x64.tar.gz"
      sha256 "e369dde81f3c8ad6b715f9dededf158dcefce1dd1fd24c9fa38717dd4ac1b471"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.0/agentsrc-v0.9.0-linux-arm64.tar.gz"
      sha256 "4b7afd0c40f5f4f699ae1bdef521d14d084733fa256d34770a2d25cc9d4cbeeb"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.0/agentsrc-v0.9.0-linux-x64.tar.gz"
      sha256 "0f3b51cbc4094a0bf557836b25fd1abaaa901f5b2d50c4402ee4707dbf8b5513"
    end
  end

  livecheck do
    url :stable
    strategy :github_latest
  end

  def install
    bin.install "arc"
    bin.install_symlink "arc" => "agents"
    bin.install_symlink "arc" => "agentsrc"
    doc.install "tui-LICENSE.txt"
  end

  test do
    assert_equal "arc v#{version}", shell_output("#{bin}/arc --version").strip
  end
end
