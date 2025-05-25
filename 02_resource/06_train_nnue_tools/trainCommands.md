cd 02_resource/06_train_nnue_tools

### Build Docker
docker build -t nnue-tools-trainer .

### Run training
docker run --gpus all -it -v $(pwd)/data:/root/data nnue-tools-trainer

cd nnue-pytorch/scripts
python3 easy_train.py \
  --experiment-name=test \
  --training-dataset=/root/data/test.binpack \
  --start-from-engine-test-net False \
  --gpus="0," \
  --start-lambda=1.0 \
  --end-lambda=0.75 \
  --gamma=0.995 \
  --lr=4.375e-4 \
  --tui=False \
  --seed=$RANDOM \
  --max_epoch=800 \
  --auto-exit-timeout-on-training-finished=900 \
  --nnue-pytorch-branch=linrock/nnue-pytorch/misc-fixes \
  --workspace-path=/root/easy-train-data \
  --network-testing-threads 8 \
  --num-workers 12