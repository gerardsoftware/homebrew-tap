class Agentsrc < Formula
  desc "Sync agent skills and MCP servers across coding tools"
  homepage "https://github.com/gerardsoftware/agentsrc"
  version "0.9.1"
  license "AGPL-3.0-only"

  on_macos do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.1/agentsrc-v0.9.1-macos-arm64.tar.gz"
      sha256 "3d7bfea4e3aced67c397acc775199f861b2e0f8e927ffabc2c5bda91eec912bf"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.1/agentsrc-v0.9.1-macos-x64.tar.gz"
      sha256 "401b6ba3c9bbf32138c40d098cbf25a685267bf20f0c054b72283f0d919ced6a"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.1/agentsrc-v0.9.1-linux-arm64.tar.gz"
      sha256 "2521ed8e6e7398702c4151746d4fef30dc8a5621a14ff566e94288ce330efc6f"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.1/agentsrc-v0.9.1-linux-x64.tar.gz"
      sha256 "d46b9a09afbbf045313ec2f78aa45199eb7a0bc381d3142c776a9284a3fe6780"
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
