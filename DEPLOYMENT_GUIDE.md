# Deployment guide

## A. Train the model first
Run `python train_model.py` in the project folder. Confirm that these files
are created:
- `artifacts/digit_model.keras`
- `artifacts/evaluation.json`

Keep the trained model file. The web application needs it to make predictions.

## B. Put the project on GitHub
1. Create a GitHub account if the group does not already have one.
2. Create a new repository named `handwritten-digit-recognizer`.
3. Upload `app.py`, `train_model.py`, `requirements.txt`, `README.md`,
   `DEPLOYMENT_GUIDE.md`, and the trained model under `artifacts/`.
4. Do not upload passwords, access tokens, or private account information.
5. Check that the repository is visible to the people who need to review it.

## C. Deploy with Streamlit Community Cloud
1. Open https://share.streamlit.io/ and sign in with GitHub.
2. Choose to create a new app and select the repository.
3. Select the branch containing the project files.
4. Set the main file path to `app.py`.
5. Deploy the app and wait for the build to finish.
6. Open the generated app URL and test it with several clear digit images.

Deployment services can change their screens and requirements. Follow the
current instructions shown by Streamlit if they differ from this guide.

## D. Test before submitting
- Confirm the public app link opens.
- Upload a clear image with one digit.
- Confirm the app returns a digit and confidence score.
- Test more than one digit.
- Record any errors and fix them before submitting the link.

Do not submit a placeholder URL as a working host link. The app URL exists
only after a successful deployment.
