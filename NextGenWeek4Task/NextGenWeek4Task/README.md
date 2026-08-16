PROJECT OBJECTIVE

The objective of this project is to build a simple machine learning model that predicts internship selection outcomes using applicant information.

The project combines data preparation, feature engineering, machine learning, model evaluation, and interpretation into a complete end-to-end workflow.

DATASET

The dataset contains internship applicant records from the previous weeks of the project.

The original dataset contains the following fields:

• Applicant Name
• Email
• Phone
• Domain Applied
• University
• Application Date
• Status

There are 99 applicant records in the original dataset.

The Status column contains three possible outcomes:

• Selected
• Rejected
• Under Review

Applicants with an Under Review status were excluded from model training because their final outcome had not been confirmed.

After removing the 31 Under Review applicants, 68 confirmed applicant records remained:

• Selected: 34
• Rejected: 34

SIMULATED FEATURES

Four additional applicant-level features were simulated for this capstone:

num_skills_listed — Number of relevant skills listed by the applicant.
has_portfolio — Whether the applicant has a portfolio.
prior_hackathon_participation — Whether the applicant previously participated in a hackathon.
statement_quality_score — A simulated score representing the quality of the applicant's statement.

These features were randomly simulated using a fixed random seed of 42.

The simulated features are not real historical applicant information and should not be interpreted as actual applicant characteristics.

METHOD

The project follows these steps:

Load the cleaned applicant dataset.
Inspect the dataset and its status distribution.
Add four simulated applicant-level features.
Remove applicants whose status is Under Review.
Convert Yes/No features into binary values:
• Yes = 1
• No = 0
Convert the target variable:
• Selected = 1
• Rejected = 0
One-hot encode Domain Applied using drop_first=True.
Exclude identifying information such as Applicant Name, Email, and Phone from the predictive features.
Split the data into 80% training and 20% testing sets.
Train a Logistic Regression model.
Generate predictions on the testing data.
Evaluate the model using accuracy, precision, recall, and a confusion matrix.
Interpret the Logistic Regression coefficients.
Discuss the limitations of the model.
MACHINE LEARNING MODEL

Logistic Regression

Logistic Regression was selected as the machine learning model because the target variable is binary:

0 = Rejected

1 = Selected

The model was trained using the training portion of the dataset and evaluated using the unseen testing portion.

An 80/20 train-test split was used with a random state of 42.

MODEL PERFORMANCE

After removing the 31 Under Review applicants, 68 confirmed applicant records remained.

The dataset was divided into training and testing sets using an 80/20 split.

The testing set contained 14 applicants.

Evaluation Metrics:

Accuracy: 35.71%

Precision: 42.86%

Recall: 37.50%

Confusion Matrix:

[[2, 5],
[4, 3]]

The confusion matrix represents:

• True Negatives = 2
• False Negatives = 5
• False Positives = 4
• True Positives = 3

The model correctly classified 5 out of the 14 testing applicants.

FEATURE INTERPRETATION

The Logistic Regression coefficients provide an indication of how each feature is associated with the model's predicted selection outcome.

Feature Coefficients:

has_portfolio: +0.2838

Domain Applied_Graphic Design: +0.2131

num_skills_listed: +0.1609

statement_quality_score: -0.0264

prior_hackathon_participation: -0.1021

Domain Applied_Cyber Security: -0.1773

Domain Applied_Data Science: -0.6804

Domain Applied_Web Development: -0.7700

Strongest Positive Feature

has_portfolio had the strongest positive coefficient:

+0.2838

This indicates a positive association with the model's predicted selection outcome.

Strongest Negative Feature

Domain Applied_Web Development had the strongest negative coefficient:

-0.7700

This indicates a negative association compared with the reference domain.

The one-hot encoded domain coefficients are interpreted relative to the reference domain created when drop_first=True was used.

Because the applicant-level features were simulated randomly for this capstone, these coefficients should not be interpreted as evidence of real-world hiring preferences or causal relationships. They only describe patterns learned from this particular simulated dataset.

MODEL LIMITATIONS

The model has several limitations:

• The four applicant-level features were simulated rather than collected from real applicant records.

• The dataset is relatively small, with only 68 confirmed outcomes after removing Under Review applicants.

• The testing set contains only 14 applicants, so the evaluation metrics may vary with a different train/test split.

• The relatively low accuracy indicates that the available features were not strong predictors of the selection outcome.

• Randomly simulated features may not represent meaningful real-world applicant characteristics.

• The model should not be used as a real applicant selection or hiring decision system.

• A larger dataset containing genuine applicant attributes and outcomes would be needed for a more reliable predictive model.