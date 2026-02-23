# Initial updates
sudo apt update
sudo apt upgrade -y

# Increase swap size to 4096MB
sudo apt install dphys-swapfile -y
sudo dphys-swapfile swapoff
sudo cat "CONF_SWAPSIZE=4096" >> /etc/dphys-swapfile
sudo dphys-swapfile setup
sudo dphys-swapfile swapon

# Install GitHub CLI
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh
gh auth login

# Install direnv
sudo apt install direnv -y
echo 'eval "$(direnv hook bash)"' >> ~/.bashrc
source ~/.bashrc
direnv allow

# Create Python virtual environment and install dependencies
python -m venv .venv
source .venv/bin/activate
pip install aider-install
aider-install
pip install -r requirements.txt

# Install llama.cpp
sudo apt install build-essential cmake git pkg-config -y
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
mkdir build
cd build
cmake .. -DLLAMA_SERVER=ON
cmake --build . --config Release -j$(nproc)

# Dowload model
hf download Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF qwen2.5-coder-1.5b-instruct-q8_0.gguf --local-dir ./models  
