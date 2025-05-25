### Build Docker
docker build -t nnue-trainer .

### Run training
cd 02_resource/04_train_stockfish

docker run --gpus all -it \
  -v $(pwd)/data:/workspace/nnue-pytorch/data \
  nnue-pytorch
docker run --gpus all -it -v $(pwd)/data:/workspace/nnue-pytorch/data nnue-pytorch

python train.py \
  --train-data data/train.binpack \
  --val-data data/val.binpack \
  --net data/network.nnue \
  --log-dir data/logs
python train.py --train-data data/test.binpack --val-data data/test.binpack --net data/nn-1c0000000000.nnue --log-dir data/logs
python train.py ./data/test.binpack ./data/test.binpack

python easy_train.py \
    --training-dataset=data/test80-2024-01-jan-2tb7p.min-v2.v6.binpack \ # see wiki on datasets
    --validation-dataset=data/test80-2024-01-jan-2tb7p.min-v2.v6.binpack \ # see wiki on datasets
    --num-workers=4 \ # enough to get good speed on pretty much all gpus
    --threads=2 \ # enough to get good speed on pretty much all gpus
    --gpus="0," \ # use only the first gpu, no multi-gpu training as of right now; if multiple gpus are specified here then just more runs will be done in parallel
    --runs-per-gpu=1 \ # you can increase it if your gpu is not saturated
    --batch-size=16384 \
    --max_epoch=600 \ # nets start getting saturated at around epoch 400
    --do-network-training=True \
    --do-network-testing=True \
    --tui=True \
    --network-save-period=10 \ # save every 10th net, you might change it depending on how much storage you're willing to use
    --random-fen-skipping=3 \
    --start-lambda=1.0 \
    --end-lambda=0.75 \
    --gamma=0.992 \ # default gamma, determines how learning rate drops after each epoch
    --lr="8.75e-4" \ # default learning rate
    --fail-on-experiment-exists=True \
    --build-engine-arch=x86-64-modern \ # you might change this to an other architecture if you CPU supports it (this is the ARCH parameter of the stockfish makefile)
    --build-threads=2 \
    --epoch-size=100000000 \ # a pretty standard value used for a long time, no need to change this, very max_epoch instead
    --validation-size=1000000 \ # validation step is not necessary so we put little work here
    --network-testing-threads=24 \ # as many as you can afford, will slow down training due to strain on memory
    --network-testing-explore-factor=1.5 \
    --network-testing-book="https://github.com/official-stockfish/books/raw/master/UHO_XXL_+0.90_+1.19.epd.zip" \
    --network-testing-nodes-per-move=20000 \ # important to use nodes instead of time for more consistent results
    --network-testing-hash-mb=8 \
    --network-testing-games-per-round=200 \
    --engine-base-branch=official-stockfish/Stockfish/master \ # setup the branch relevant to your training run
    --engine-test-branch=official-stockfish/Stockfish/master \ # setup the branch relevant to your training run
    --nnue-pytorch-branch=glinscott/nnue-pytorch/master \ # setup the branch relevant to your training run
    --workspace-path=./easy_train_data \ # change to wherever you want all data to be stored
    --experiment-name=test # change to whatever you like, don't use whitespaces
python scripts/easy_train.py --training-dataset=data/test.binpack --validation-dataset=data/test.binpack --do-network-training=True --do-network-testing=True --network-save-period=10 --workspace-path=./easy_train_data --experiment-name=test

python match.py \
  --engine-1 path/to/stockfish1 \
  --engine-2 path/to/stockfish2 \
  --net-1 data/network1.nnue \
  --net-2 data/network2.nnue

### Tensorboar
http://localhost:6006