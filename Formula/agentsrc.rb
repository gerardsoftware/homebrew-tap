class Agentsrc < Formula
  desc "Sync agent skills and MCP servers across coding tools"
  homepage "https://github.com/gerardsoftware/agentsrc"
  version "0.7.0"
  license "AGPL-3.0-only"

  on_macos do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.7.0/agentsrc-v0.7.0-macos-arm64.tar.gz"
      sha256 "ae172c3f601fdd99f940a4bddc1eb33054e9a1cfb998e7820099c1523daccf18"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.7.0/agentsrc-v0.7.0-macos-x64.tar.gz"
      sha256 "66b26d715c9bf4e28edbda1611785975386347f80b7d4be895f1572ab259e39a"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.7.0/agentsrc-v0.7.0-linux-arm64.tar.gz"
      sha256 "0a95adc6fd960897210c72a1096e7f0b642d305ff174c1cc3293a70060eaf30b"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.7.0/agentsrc-v0.7.0-linux-x64.tar.gz"
      sha256 "d678368a33bcb14505425976809119b4b5dbd1759e092bff81dc790324e1aecc"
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
