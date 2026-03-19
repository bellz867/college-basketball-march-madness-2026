# March Madness Survivor Pool Prediction Engine (2026)

A custom Django-based prediction engine designed to optimize entries for a complex, single-use NCAA March Madness survivor pool.

## The Strategy
This engine uses a **Monte Carlo Tree Search (MCTS)** to evaluate the optimal path through the tournament bracket. Because pool rules state a team can only be used *once* across the entire tournament, the engine balances two conflicting goals:
1. **Survival:** Maximizing the win probability of the chosen team for the current round.
2. **Tiebreaker Value:** Prioritizing higher seed numbers (underdogs) to maximize the final tiebreaker score, while saving high-probability assets (like #1 seeds) for later, riskier rounds.

## Prerequisites
* [Docker](https://www.docker.com/products/docker-desktop/) installed and running.
* [Visual Studio Code](https://code.visualstudio.com/).
* The [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) extension for VS Code.

## Development Environment Setup

This project uses an Ubuntu 24.04 Dev Container managed by `uv`, an extremely fast Python package and project manager.

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/bellz867/college-basketball-march-madness-2026.git](https://github.com/bellz867/college-basketball-march-madness-2026.git)
   cd college-basketball-march-madness-2026

2. **Open in Dev Container:**
    Open the folder in VS Code.

    Press Cmd/Ctrl + Shift + P to open the Command Palette.

    Select Dev Containers: Reopen in Container.

    Note: The container will automatically install Python 3.12, configure uv, and install the required dependencies (Django, requests) upon its first boot.


## Running the Engine

Once the terminal prompt turns yellow with your current git branch, your isolated environment is ready.

1. **Apply the Database Schema:**
    The SQLite database tracks your 5 entries, the 64 tournament teams, and enforces the "single-use" rule.

    ```bash
    uv run python manage.py makemigrations engine
    uv run python manage.py migrate
    ```
2. **Start the Local Server:**

    ```bash
    uv run python manage.py runserver
    ```
    Access the dashboard in your browser at http://127.0.0.1:8000.

## Data Synchronization
Tournament odds and game statuses are pulled via an undocumented ESPN API endpoint. To update the database with the latest win probabilities:

 - Click the "Sync ESPN Data" button on the local dashboard.

 - Recommended: Run this once at the end of each tournament day to capture final scores and updated probabilities for the next round.