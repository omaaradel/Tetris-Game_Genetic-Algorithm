# Tetris-Game_Genetic-Algorithm
## Modeling Human-Like Gameplay Strategies Using Genetic Algorithms
### Overview

This project implements a Genetic Algorithm (GA) to evolve an intelligent agent capable of playing Tetris.
Instead of relying on traditional machine learning models such as neural networks or SVMs, the system uses evolutionary search techniques to optimize gameplay heuristics over multiple generations.

The agent evaluates possible moves based on features of the board state (such as column heights, gaps, and smoothness). Over time, the GA adapts the weights of these features to maximize performance, leading to improved line-clearing ability and longer survival.

The project demonstrates how evolutionary optimization can be used for adaptive decision-making in sequential, real-time environments.

### Key Features

Genetic Algorithm Framework

Implements selection, crossover, and mutation operators.

Evolves feature weights (chromosomes) across generations.

Heuristic Evaluation Function

Considers board height, number of holes, bumpiness, and line clears.

Rates every possible move to select the most promising action.

Training and Testing Loop

Trains populations over 300–500 iterations.

Evaluates top-performing agents over 600 games for stability.

### Modular Architecture

Game Environment: Tetris logic implemented in Python with Pygame.

Decision Engine: AI agent evaluates and executes moves.

Training Framework: Runs simulations, tracks scores, and logs performance metrics.

### Results

Agents trained with the GA significantly improved line-clearing efficiency compared to baseline random heuristics.

Evolved strategies reduced early game-over events and produced longer survival times.

Performance metrics (scores, survival length, lines cleared) were logged and saved for analysis.

### Technologies Used

Language: Python

Libraries: Pygame

Techniques: Genetic Algorithms, Heuristic Search, Object-Oriented Programming
