GROUP 5 – HANDWRITTEN DIGIT RECOGNITION SYSTEM

1. Introduction

Handwritten digit recognition is a machine learning application that enables computers to identify numerical digits written by humans. Handwriting differs from person to person, making automatic recognition a challenging task.

This project develops a Handwritten Digit Recognition System using Python and a Convolutional Neural Network (CNN). The system is trained with the MNIST dataset to recognize handwritten digits from 0 to 9. A Streamlit web application provides an interface where users can upload an image and receive a prediction.

2. Aim and Objectives

The aim of this project is to develop a machine learning system that can recognize handwritten numerical digits.

The objectives are to:

* Understand how machine learning can be applied to image classification.
* Use the MNIST dataset to train a recognition model.
* Develop a Convolutional Neural Network for digit classification.
* Evaluate the trained model using test data.
* Build a simple web application for making predictions.
* Deploy the application online using Streamlit Community Cloud.

3. Dataset Description

The project uses the MNIST handwritten digit dataset, a widely used dataset for training and evaluating digit recognition systems.

The dataset contains grayscale images of handwritten digits from 0 to 9. Each image is 28 × 28 pixels.

The dataset is divided into training and testing data. The training data teaches the model to recognize digit patterns, while the test data is used to evaluate its performance on unseen examples.

Dataset source: https://keras.io/api/datasets/mnist/

4. Methodology

The project followed these stages:

4.1 Data Loading and Preprocessing

The MNIST dataset was loaded using TensorFlow/Keras. The image data was prepared for training by normalizing pixel values and arranging the images into the input format required by the CNN.

4.2 Model Development

A Convolutional Neural Network (CNN) was developed to identify patterns and features in handwritten digit images.

CNNs are suitable for image recognition because they learn visual features such as edges, shapes and patterns.

4.3 Model Training

The model was trained using the MNIST training dataset over 10 epochs. During training, it learned to associate image patterns with their corresponding digit labels.

4.4 Model Evaluation

The trained model was evaluated using the MNIST test dataset.

The recorded evaluation results were:

* Test Accuracy: 99.18%
* Test Loss: 0.0248

4.5 Application Development

A web application was developed using Streamlit. It allows users to upload an image of a handwritten digit and receive the model’s predicted digit.

The application also displays a confidence score for its prediction.

5. Tools and Technologies

The following tools and technologies were used:

Tool	Purpose
Python	Main programming language
TensorFlow/Keras	Building and training the model
CNN	Image classification
MNIST	Training and testing dataset
NumPy	Numerical operations
Streamlit	Web application
Google Colab	Model training environment
GitHub	Source code hosting
Streamlit Community Cloud	Application deployment

6. System Implementation

The system consists of two major parts:

Model Training: The CNN model is trained using the MNIST dataset and saved in Keras format for later use.

Web Application: The Streamlit application loads the saved model, accepts an uploaded image, processes the image and displays the predicted digit with its confidence score.

The training process and application are separated so that the model does not need to be retrained whenever a user opens the application.

7. Results and Performance

The model achieved a test accuracy of 99.18% and a test loss of 0.0248 after 10 training epochs.

During a live application test, an uploaded handwritten digit was correctly predicted as 7, with a displayed confidence score of 99.6%.

These results demonstrate that the trained model can recognize handwritten digits from the tested images.

8. Challenges Encountered

Some challenges encountered during the project included:

* Setting up the required Python environment.
* Installing and managing machine learning dependencies.
* Training and saving the model correctly.
* Organizing the model file in the correct repository folder.
* Connecting the trained model to the Streamlit application.
* Deploying the application successfully.

Google Colab was used for model training, while GitHub and Streamlit Community Cloud were used to manage and deploy the application.

9. Limitations

The current system is designed primarily for recognizing individual handwritten digits using the MNIST dataset.

Its performance may vary when users upload images that differ significantly from the dataset, such as poorly lit photographs, multiple digits in one image or unusual handwriting styles.

10. Future Improvements

Future improvements could include:

* Supporting handwritten letters and symbols.
* Recognizing multiple digits in a single image.
* Improving image preprocessing for real-world photographs.
* Expanding the training dataset with more handwriting styles.
* Adding a drawing canvas so users can write digits directly in the application.
* Providing more detailed model evaluation visualizations.

11. Conclusion

The Handwritten Digit Recognition System demonstrates how machine learning and deep learning can be used to solve an image classification problem.

Using a Convolutional Neural Network trained on the MNIST dataset, the project successfully developed a model capable of recognizing handwritten digits from 0 to 9.

The model achieved a test accuracy of 99.18%, and the trained model was integrated into a Streamlit application and deployed online.

The project provides practical experience in data preparation, model training, evaluation, application development and deployment.

12. Project Links

Live Application:
https://group5-handwritten-digit-recognition-vp8de7ezcutfwvlipvb5w3.streamlit.app/

GitHub Repository:
https://github.com/Victor123-cell/group5-handwritten-digit-recognition

Dataset:
https://keras.io/api/datasets/mnist/
