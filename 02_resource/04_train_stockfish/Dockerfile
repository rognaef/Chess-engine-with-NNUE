# Base image with CUDA, Python, and PyTorch pre-installed
FROM pytorch/pytorch:2.2.2-cuda11.8-cudnn8-runtime

# Install necessary packages
RUN apt-get update && apt-get install -y \
    git \
    cmake \
    build-essential \
    wget \
    unzip \
    libomp-dev \
    && apt-get clean

# Set working directory
WORKDIR /workspace

# Clone the repository
RUN git clone https://github.com/official-stockfish/nnue-pytorch.git

WORKDIR /workspace/nnue-pytorch

# Optional: Checkout a specific commit or branch
# RUN git checkout <commit-hash-or-branch>

# Install Python dependencies
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Create a volume mount point (you can mount data into this path)
VOLUME ["/workspace/nnue-pytorch/data"]

# Default command can be overridden
CMD ["/bin/bash"]
