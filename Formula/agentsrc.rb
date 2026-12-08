class Agentsrc < Formula
  desc "Sync agent skills and MCP servers across coding tools"
  homepage "https://github.com/gerardsoftware/agentsrc"
  version "0.6.0"
  license "AGPL-3.0-only"

  on_macos do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.6.0/agentsrc-v0.6.0-macos-arm64.tar.gz"
      sha256 "7bffb6c9dae6c7330088358c8c67fd85c70a74602320ea5a89fbff7d667588aa"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.6.0/agentsrc-v0.6.0-macos-x64.tar.gz"
      sha256 "30e589601a30c7d5d54d1844d543d640cc20b215253e0ac0f8c9f7d87adda5a4"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.6.0/agentsrc-v0.6.0-linux-arm64.tar.gz"
      sha256 "9dba2ded34b14664c22102a61857bdfacf3815ec69e7acdbb02b36571f8fd29d"
    end

    on_intel do
      url "https://github.com/gerardsoftware/agentsrc/releases/download/v0.6.0/agentsrc-v0.6.0-linux-x64.tar.gz"
      sha256 "5774afdc759b629b010cb503506afd0b5fe68d36aae3ce647262a37b8e71007f"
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
