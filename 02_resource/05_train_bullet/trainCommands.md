cd 02_resource/05_train_bullet

### Build Docker
docker build -t bullet-trainer .

### Run training
docker run --rm -v $(pwd)/data:/data bullet-trainer
