class Agentsrc < Formula
  desc "Sync agent skills and MCP servers across coding tools"
  homepage "https://github.com/gerardsoftware/agentsrc"
  version "0.8.1"
  license "AGPL-3.0-only"

  on_macos do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.1/agentsrc-v0.8.1-macos-arm64.tar.gz"
      sha256 "bb15fb8ee335963354ff55f3e3391ef76ed42ee1f717163c098be0a13df2f063"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.1/agentsrc-v0.8.1-macos-x64.tar.gz"
      sha256 "a31d82fd1ed7701f944a168c68768eaeddcedfa8d7c165ac51f4672b7ffc6466"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.1/agentsrc-v0.8.1-linux-arm64.tar.gz"
      sha256 "41c7fc45d82c4a388f07a2bd79db6850943805fbf3ce7870e6db0b5a7a0316fe"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.8.1/agentsrc-v0.8.1-linux-x64.tar.gz"
      sha256 "dbae4491365f842ced6cbf2747dda34c918601b1e1d5445be2736637acd379b2"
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
