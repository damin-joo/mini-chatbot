# Mini Chatbot

This project is a simple chatbot implementation using NLTK, TensorFlow, and Flask. It includes a Jupyter Notebook for training the model and a Flask application for the web interface.

## Project Structure

- `ChatBot.ipynb`: Jupyter Notebook used to train the neural network model. It processes `intents.json` and saves the trained model (`chatbot_model.h5`) and preprocessing data (`words.npy`, `classes.npy`).
- `app.py`: Flask web application that loads the trained model and serves the chatbot interface.
- `chatbot.py`: Terminal-based chatbot script that loads the trained model and allows you to chat in the command line.
- `intents.json`: JSON file containing the training data (intents, patterns, and responses).
- `templates/`: Directory containing HTML templates for the web interface.
- `static/`: Directory containing static assets (CSS, JS).

## Dependencies

To run this project, you need the following Python packages:

- `Flask`
- `nltk`
- `numpy`
- `tensorflow`

## Installation

1.  **Clone the repository:**

    ```bash
    git clone <repository-url>
    cd mini-chatbot
    ```

2.  **Create and activate a virtual environment (recommended):**

    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## Usage

### 1. Train the Model

Before running the chatbot, you need to train the model.

1.  Open `ChatBot.ipynb` in VS Code or Jupyter Notebook.
2.  Run all the cells.
3.  This will generate three files:
    - `chatbot_model.h5`
    - `words.npy`
    - `classes.npy`

### 2. Run the Chatbot Application

You can run the chatbot in two ways:

#### Option A: Web Interface (Flask)

Start the Flask server:

```bash
python app.py
```

The application will start running at `http://127.0.0.1:5000/`. Open this URL in your web browser to interact with the chatbot.