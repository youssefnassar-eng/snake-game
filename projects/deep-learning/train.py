"""Train a simple Keras neural network on MNIST."""
from pathlib import Path
import tensorflow as tf

ROOT = Path(__file__).parent
SEED = 42

def main() -> None:
    tf.keras.utils.set_random_seed(SEED)
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
    x_train = x_train.astype("float32") / 255.0
    x_test = x_test.astype("float32") / 255.0

    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(28, 28)),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(128, activation="relu"),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(10, activation="softmax"),
    ])
    model.compile(
        optimizer="adam",
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    model.summary()
    model.fit(x_train, y_train, validation_split=0.1, epochs=5, batch_size=128)
    loss, accuracy = model.evaluate(x_test, y_test, verbose=0)
    print(f"Test loss: {loss:.4f} | Test accuracy: {accuracy:.4f}")
    model.save(ROOT / "mnist_classifier.keras")
    print("Saved mnist_classifier.keras")

if __name__ == "__main__":
    main()
