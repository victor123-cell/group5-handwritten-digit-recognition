# Group 5 — Handwritten Digit Recognition

This project uses a convolutional neural network (CNN) trained on the MNIST
dataset to classify images of handwritten digits from 0 to 9.

## Run the project

1. Install Python 3.10 or newer.
2. Install packages: `pip install -r requirements.txt`
3. Train the model: `python train_model.py`
4. Start the app: `streamlit run app.py`

The first training run downloads MNIST. The training script saves the model
and evaluation result in the `artifacts` folder.

## Dataset
MNIST is a public dataset of 28 × 28 grayscale handwritten digit images.
Keras provides access through `keras.datasets.mnist`.

## Group members
1. Adebesin Victor Oluwatimileyin
2. Peter Emosivbe' Pierre
3. Ilozumba Nathaniel Chukwubuikem
4. Ibeh David Chukwuma
5. Agbaje Samuel Ifeoluwa
6. Aworetan Olabowale
7. Adesina Samuel

## Results
Add the actual test accuracy printed by `train_model.py` after running it.
Do not report a result until the model has been trained and evaluated.
