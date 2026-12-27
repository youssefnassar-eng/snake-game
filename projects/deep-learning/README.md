# MNIST Handwritten Digit Classifier

A compact TensorFlow/Keras neural-network project for classifying handwritten digits (0–9). It trains a dense baseline model, evaluates it on the official test split and saves the trained model.

## Run

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python train.py
```

The Keras MNIST loader downloads the dataset on first run, so an internet connection is needed initially. Training may take longer on CPU.

## Model

- Input: 28×28 grayscale images normalized to [0, 1]
- Flatten layer
- Dense 128 ReLU + Dropout
- Dense 10 softmax outputs
- Adam optimizer and sparse categorical cross-entropy

This is an educational baseline, not a production OCR system.

## Skills

Neural networks, TensorFlow/Keras, image normalization, train/validation workflow, multiclass classification and model evaluation.
