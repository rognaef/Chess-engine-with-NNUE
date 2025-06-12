# EVA Deep Reinforcement Learning

## Introduction
This project aims to develop a chess-playing bot. The bot will leverage modern RL techniques to enhance efficiency and strategic play while focusing on computational efficiency and performance. The recent closed kaggle competition, the FIDE-Google Efficiency Chess AI Challenge, highlighted the importance of creating strong yet computationally efficient chess engines.

## Definition
For game simulation and RL environment the kaggle framework should be used. With deep RL techniques such as Deep Q-Learning, PPO or A2C a efficient bot should be trained. New tactics from the kaggle challenge can also be incorporated into the training of the bot.

## Evaluation
For performance evaluation the bot should compete against different levels of oppenents. In ascending order of difficulty this would be a human opponent, bots from the comunity (e.g. from the kaggle competition) and established chess engines (e.g. Stockfish).

## Install
To play against the engine (stockfish or keras) create a venv and install the docker with:

```console
>python -m venv NAME
>venv\Scripts\activate.bat
>pip install -r requirements.txt
>cd 00_src\chess_bot\stockfish
>docker build -t stockfish .
```

On Windows the 00_src\play_cli_chess.bat can be exetuted to play against stockfish.

In 00_src\model can other models be placed to play against.

## References
- Kaggle: FIDE & Google Efficient Chess AI Challenge (<https://www.kaggle.com/competitions/fide-google-efficiency-chess-ai-challenge>)
- Stockfish (<https://github.com/official-stockfish/Stockfish>)
