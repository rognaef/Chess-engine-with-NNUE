FROM rust:1.83-slim

# Set environment
ENV USER=bullet
ENV HOME=/home/$USER
ENV DEBIAN_FRONTEND=noninteractive

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    pkg-config \
    git \
    curl \
    libssl-dev \
    ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# Create non-root user
RUN useradd -m $USER
WORKDIR $HOME

# Copy project files (adjust as needed)
COPY ./bullet ./bullet_project

# Set working directory to example training dir
WORKDIR $HOME/bullet_project

# Build the project to cache dependencies
RUN cargo build --release

# Set working directory to example training dir
WORKDIR $HOME/bullet_project/examples

# Set up the expected /data mount path
RUN mkdir -p /data
VOLUME ["/data"]

# Run the binary by default
# Replace `train` with your actual example file name if it's not main.rs
CMD ["cargo", "run", "--release", "--example", "train"]
