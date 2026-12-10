class Agentsrc < Formula
  desc "Sync agent skills and MCP servers across coding tools"
  homepage "https://github.com/gerardsoftware/agentsrc"
  version "0.8.0"
  license "AGPL-3.0-only"

  on_macos do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.0/agentsrc-v0.8.0-macos-arm64.tar.gz"
      sha256 "d4243108a38fe351ab45bc5a6c280b2f54be6d8b38f3a7e143d18667de28962a"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.0/agentsrc-v0.8.0-macos-x64.tar.gz"
      sha256 "b5b67a53c644885a2cb1ebda50c9b2580d9bdd12e41db63616189e01bced74c3"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.0/agentsrc-v0.8.0-linux-arm64.tar.gz"
      sha256 "4be7bfa8b3c480bf4a510f096bda424f66d04f34a3bf7400e4093a35df7a59fb"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.0/agentsrc-v0.8.0-linux-x64.tar.gz"
      sha256 "af301c13885cf5d9a52fd7cfa0a91c96ba79ebacb525a91c1e56d25e868da2db"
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
