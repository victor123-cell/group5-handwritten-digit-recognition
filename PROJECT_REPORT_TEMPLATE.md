# HANDWRITTEN DIGIT RECOGNITION USING MACHINE LEARNING

**Group:** 5  
**Department:** [Insert department]  
**Course:** [Insert course title/code]  
**Institution:** [Insert institution]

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
**Test accuracy:** [Insert the actual test accuracy printed by the training run]  
**Test loss:** [Insert the actual test loss]  
Discuss examples where the model predicted correctly and any errors observed.
Do not invent results or screenshots.

## 8. Challenges and solutions
Complete this section from the group's actual experience. Possible areas to
discuss, if they genuinely occurred, include preparing images in the format
expected by the model, installing libraries, training time, and deployment
configuration. State what the group actually did to address each issue.

## 9. Group members and contributions
List each member's actual contribution. Confirm the allocation with all group
members before submission; do not claim work that a member did not perform.

1. Adebesin Victor Oluwatimileyin — [Actual contribution]
2. Peter Emosivbe' Pierre — [Actual contribution]
3. Ilozumba Nathaniel Chukwubuikem — [Actual contribution]
4. Ibeh David Chukwuma — [Actual contribution]
5. Agbaje Samuel Ifeoluwa — [Actual contribution]
6. Aworetan Olabowale — [Actual contribution]
7. Adesina Samuel — [Actual contribution]

## 10. Conclusion
Summarise what the group built, what the evaluation showed, and what could be
improved in future work. Base the conclusion on the completed implementation
and measured results.

## 11. Project links
- Host link: [Insert working deployed application URL]
- Dataset link: https://keras.io/api/datasets/mnist/
- Repository link: [Insert public GitHub repository URL]
