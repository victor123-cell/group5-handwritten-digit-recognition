# HANDWRITTEN DIGIT RECOGNITION USING MACHINE LEARNING

**Group:** 5  
**Department:** Information Technology

**Course:** Introduction To Machine Learning(BU-COS 325)  
**Group:** Group A

## 1. Introduction
Handwritten digits can look different from one person to another. This project
develops a machine-learning application that predicts which digit, from 0 to 9,
appears in an uploaded handwritten image.

## 2. Aim and objectives
The aim is to build a system that recognises handwritten numerical digits.
The objectives are to:
- obtain and inspect a labelled handwritten-digit dataset;
- prepare the images for model training;
- train a convolutional neural network;
- evaluate the model using test data; and
- create a simple interface for image upload and prediction.

## 3. Dataset
The project uses the MNIST dataset supplied through Keras. Its images are
28 × 28 pixels, grayscale, and labelled with digits from 0 to 9. The data is
divided into training and test sets by the dataset provider.

## 4. Tools and technologies
- Python
- TensorFlow and Keras
- MNIST dataset
- Streamlit
- Google Colab (for notebook-based training)

## 5. Methodology
The images are converted to numerical arrays and pixel values are scaled to
the range 0 to 1. A convolutional neural network is trained to learn image
features and classify each image into one of ten digit classes. The trained
model is evaluated on the separate MNIST test set. A Streamlit interface
allows a user to upload an image and view the predicted digit.

## 6. Implementation
Describe the training process, model layers, application interface, and how
the saved model is loaded by the application. Include screenshots from the
actual notebook and running application.

## 7. Results and discussion
Test Accuracy: 99.18%

Test Loss: 0.0248

The model achieved a test accuracy of 99.18% after 10 training epochs, with a test loss of 0.0248. This indicates that the model performed very well on the MNIST test dataset.

During testing, the model correctly predicted an uploaded handwritten digit 7, with a confidence score of 99.6% on the deployed application.

The model is designed to recognize handwritten digits from 0 to 9. However, its performance may vary depending on image quality and handwriting style.

## 8. Challenges and solutions

During the development of this project, we encountered some challenges:

1. Python Environment Setup: Installing and configuring the required Python environment and machine learning libraries was challenging. We used Google Colab to provide a suitable environment for training the model.
2. Model Training: Training the CNN model required proper preparation of the dataset and selection of suitable training settings. We used TensorFlow/Keras and trained the model for 10 epochs.
3. Saving the Trained Model: We needed to ensure that the trained model was saved correctly and made available to the application. We saved the model in Keras format (digit_model.keras).
4. Application Deployment: Connecting the trained model to the Streamlit application and deploying it online required proper file organization and dependency configuration. We used GitHub and Streamlit Community Cloud to deploy the application successfully.

These challenges were addressed through the use of Google Colab, proper project organization, and the required deployment tools.

## 9. Group members and contributions


1. Adebesin Victor Oluwatimileyin — [Led the project development, trained the CNN model, developed the Streamlit application, managed GitHub and deployment, and coordinated the overall implementation.]
2. Peter Emosivbe' Pierre — [Assisted with dataset research and understanding the MNIST dataset.]
3. Ilozumba Nathaniel Chukwubuikem — [Contributed to project research and documentation.]
4. Ibeh David Chukwuma — [Assisted with researching the CNN model and its application in image recognition.]
5. Agbaje Samuel Ifeoluwa — [Contributed to testing and reviewing the model's predictions.]
6. Aworetan Olabowale — [Assisted with researching the application interface and system functionality.]
7. Adesina Samuel — [Contributed to organizing project information and documentation.]

## 10. Project links
- Host link: https://group5-handwritten-digit-recognition-vp8de7ezcutfwvlipvb5w3.streamlit.app/
- Dataset link: https://keras.io/api/datasets/mnist/
- Repository link: https://github.com/Victor123-cell/group5-handwritten-digit-recognition
