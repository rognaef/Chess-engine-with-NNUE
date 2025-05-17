# Stage 1: Build Stockfish
FROM ubuntu:22.04 AS builder

# Install dependencies
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    build-essential \
    git \
    wget \
    ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Clone the Stockfish repository
RUN git clone https://github.com/official-stockfish/Stockfish.git /stockfish

# Build Stockfish
WORKDIR /stockfish/src
RUN make -j$(nproc) build ARCH=x86-64-modern

# Stage 2: Create a minimal runtime image
FROM ubuntu:22.04

# Install necessary runtime dependencies
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    libgomp1 \
    ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Copy the Stockfish binary from the builder stage
COPY --from=builder /stockfish/src/stockfish /usr/local/bin/stockfish

# Set Eval to custom nnue
# COPY your_custom.nnue /usr/local/share/stockfish/your_custom.nnue
# ENV STOCKFISH_EVAL_FILE=/usr/local/share/stockfish/your_custom.nnue

# Set default command
ENTRYPOINT ["stockfish"]
