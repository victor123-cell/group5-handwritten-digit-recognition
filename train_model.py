from pathlib import Path
import json
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

Path("artifacts").mkdir(exist_ok=True)

# Load the MNIST handwritten digit dataset.
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()

# Scale pixel values to the range 0-1 and add a grayscale channel.
x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0
x_train = x_train[..., None]
x_test = x_test[..., None]

# Build a convolutional neural network for digit classification.
model = keras.Sequential([
    layers.Input(shape=(28, 28, 1)),
    layers.Conv2D(32, 3, activation="relu"),
    layers.MaxPooling2D(2),
    layers.Conv2D(64, 3, activation="relu"),
    layers.MaxPooling2D(2),
    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.3),
    layers.Dense(10, activation="softmax"),
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"],
)

early_stop = keras.callbacks.EarlyStopping(
    monitor="val_loss", patience=2, restore_best_weights=True
)

history = model.fit(
    x_train, y_train,
    validation_split=0.1,
    epochs=10,
    batch_size=128,
    callbacks=[early_stop],
)

test_loss, test_accuracy = model.evaluate(x_test, y_test, verbose=0)
model.save("artifacts/digit_model.keras")

results = {
    "test_accuracy_percent": round(float(test_accuracy) * 100, 2),
    "test_loss": round(float(test_loss), 4),
    "epochs_completed": len(history.history["loss"]),
}
Path("artifacts/evaluation.json").write_text(json.dumps(results, indent=2))
print(json.dumps(results, indent=2))
