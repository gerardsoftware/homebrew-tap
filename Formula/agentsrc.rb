class Agentsrc < Formula
  desc "Sync agent skills and MCP servers across coding tools"
  homepage "https://github.com/gerardsoftware/agentsrc"
  version "0.9.2"
  license "AGPL-3.0-only"

  on_macos do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.2/agentsrc-v0.9.2-macos-arm64.tar.gz"
      sha256 "9bfd0dc3a1a345f06f77a5771dd0b587b993a97948d87db62c3ac8e6ddfb12f8"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.2/agentsrc-v0.9.2-macos-x64.tar.gz"
      sha256 "14f15d133286c5b48d32a6c5e91ee4f391d458796b197e9104408c267f8902ac"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.2/agentsrc-v0.9.2-linux-arm64.tar.gz"
      sha256 "1484a073bfde331e260aa40b60e873df361788e87a6933db54a19a6a57fdc7bb"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.9.2/agentsrc-v0.9.2-linux-x64.tar.gz"
      sha256 "d6ae9a28afec5d35b7c9cd9c7ba9c4853015a26bc3dd2b17649d27df4a47678a"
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
