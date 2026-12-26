# Movie Review Sentiment Analysis

A command-line tool that classifies movie reviews as **POSITIVE** or **NEGATIVE** using a fine-tuned DistilBERT model. Each prediction includes a confidence score.

## Features

- Loads a locally saved, fine-tuned DistilBERT model
- Interactive command-line interface for testing reviews
- Shows the predicted sentiment and confidence as a percentage
- Type `quit` at any time to exit

## Project Structure

```text
sentiment-analysis/
├── sentiment-analyzer-copy.py   # Main command-line application
├── fine_tuned_sentiment_model/  # Fine-tuned model and tokenizer files
├── venv/                        # Virtual environment (created during installation)
├── README.md                    # Detailed documentation
└── README-brief.md              # This brief documentation
```

## Requirements

- Python 3
- `transformers`
- `torch`

## Installation

1. Open the command line (Command Prompt) in the project folder:

   ```cmd
   cd C:\Users\rashd\Documents\sentiment-analysis
   ```

2. Create a virtual environment called `venv`:

   ```cmd
   python -m venv venv
   ```

3. Activate the virtual environment:

   ```cmd
   venv\Scripts\activate
   ```

   Your command-line prompt should now start with `(venv)`.

4. Install the dependencies:

   ```cmd
   pip install transformers torch
   ```

Next time you use the project, you only need to activate the existing environment again with `venv\Scripts\activate` — you do not need to recreate it or reinstall the dependencies. Type `deactivate` when you want to leave the virtual environment.

## Usage

With the virtual environment activated, run this from the project folder:

```cmd
python sentiment-analyzer-copy.py
```

Then enter a movie review when prompted:

```text
Enter review: This film was brilliant from start to finish.
→ Sentiment:  POSITIVE
→ Confidence: 98.42%
```

Type `quit` to close the program.

## Model Information

| Property | Value |
| --- | --- |
| Model type | DistilBERT for sequence classification |
| Task | Binary sentiment classification |
| Labels | `NEGATIVE` / `POSITIVE` |
| Maximum token length | 512 |
| Framework | Hugging Face Transformers |

## Notes

- The model path is currently set in `sentiment-analyzer-copy.py` to `C:\Users\rashd\Documents\sentiment-analysis\fine_tuned_sentiment_model`. Update `MODEL_PATH` if you move the project.
- Very long reviews may need to be shortened, as DistilBERT accepts a maximum of 512 tokens.
