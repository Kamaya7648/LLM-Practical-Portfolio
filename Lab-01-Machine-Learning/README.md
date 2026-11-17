# Lab 01: Sentiment Analysis Using Traditional Machine Learning

**Module:** PUSL 3205 Large Language Models and Generative AI
**Status:** Completed

## Objective
Practice basic NLP tasks by building a sentiment classifier with traditional machine learning: text preprocessing, Bag-of-Words feature extraction, model training and evaluation.

## Dataset
**Sentiment Labelled Sentences** (UCI Machine Learning Repository)
https://archive.ics.uci.edu/dataset/331/sentiment%2Blabelled%2Bsentences

- 3,000 sentences from three sources: Amazon, IMDB and Yelp (1,000 each)
- Each sentence is labelled `1` (positive) or `0` (negative)
- The classes are balanced: 1,500 positive and 1,500 negative

## Tools and Libraries
Python, Pandas, NumPy, NLTK, Scikit-learn, Matplotlib, Seaborn

## Folder Structure
```
Lab-01-Machine-Learning/
├── README.md
├── data/
│   ├── amazon_cells_labelled.txt
│   ├── imdb_labelled.txt
│   └── yelp_labelled.txt
├── notebook/
│   └── lab01_sentiment_analysis.ipynb
└── screenshots/
    ├── Figure 01[Task 03 - Plot diagrams].png
    ├── Figure 01[Task 07 - Confusion matrix (Additional)].png
    ├── Table 1[Task 01- output].png
    └── Table 2[Task 02 - comparing text with clean text].png
```

## Methodology

| Task | What I did |
|---|---|
| 1. Load the data | Read the three `.txt` files (tab-separated, no header) and combined them into one DataFrame of 3,000 rows with `text`, `label` and `source` columns. |
| 2. Preprocess | Converted text to lowercase, removed punctuation and special characters, removed extra whitespace, and stored the result in a new `clean_text` column. Compared original and cleaned text side by side. |
| 3. Explore | Displayed sample positive and negative sentences, and plotted the 15 most frequent words in each class (stopwords removed for the charts only). |
| 4. Split | 80% training (2,400 sentences) and 20% testing (600 sentences), stratified by label so both sets keep the same class balance (`random_state=42`). |
| 5. Bag-of-Words | Used `CountVectorizer`, fitted on the training set only and then applied to the test set to avoid data leakage. Stopwords were kept so negations such as "not" are preserved. The vocabulary contained 4,479 features. |
| 6. Train | Trained two models on the BoW features: Logistic Regression and Linear SVM. |
| 7. Evaluate | Measured accuracy, precision, recall and F1-score for both models, and plotted a confusion matrix for Logistic Regression (additional part). |
| 8. Test | Wrote a `predict_sentiment()` function and tested it on new sentences. |

## Results

### Task 1: Loading the data
The combined dataset has 3,000 rows and is perfectly balanced (1,500 negative, 1,500 positive).

![Task 1 output](screenshots/Table%201%5BTask%2001-%20output%5D.png)

### Task 2: Original vs preprocessed text
Preprocessing lowercased the text and stripped punctuation, e.g. "Good case, Excellent value." became "good case excellent value".

![Task 2 comparison](screenshots/Table%202%5BTask%2002%20-%20comparing%20text%20with%20clean%20text%5D.png)

### Task 3: Most frequent words in positive and negative reviews
![Task 3 word frequency plots](screenshots/Figure%2001%5BTask%2003%20-%20Plot%20diagrams%5D.png)

### Task 7: Model performance

**Overall**

| Model | Accuracy | Macro Precision | Macro Recall | Macro F1 |
|---|---|---|---|---|
| Logistic Regression | 0.82 | 0.82 | 0.82 | 0.82 |
| Linear SVM | 0.81 | 0.81 | 0.81 | 0.81 |

**Per class**

| Model | Class | Precision | Recall | F1-score |
|---|---|---|---|---|
| Logistic Regression | Negative | 0.84 | 0.79 | 0.82 |
| Logistic Regression | Positive | 0.80 | 0.85 | 0.83 |
| Linear SVM | Negative | 0.84 | 0.76 | 0.80 |
| Linear SVM | Positive | 0.78 | 0.86 | 0.82 |

**Confusion matrix (Logistic Regression):**

![Confusion matrix](screenshots/Figure%2001%5BTask%2007%20-%20Confusion%20matrix%20%28Additional%29%5D.png)

Of the 600 test sentences, 493 were classified correctly: 238 negative and 255 positive. 62 negative sentences were wrongly predicted as positive, and 45 positive sentences were wrongly predicted as negative.

### Task 8: Test on new sentences

| Sentence | Predicted | Correct? |
|---|---|---|
| "The food was absolutely amazing and the staff were very lovely" | Positive | Yes |
| "This was a utter waste of my time and money" | Negative | Yes |
| "The movie was not that great" | Positive | No |

## Observations
- **Word frequencies:** Strongly positive words such as "great", "good", "best", "love" and "excellent" dominate the positive reviews, while "bad" is the most frequent word in the negative reviews, followed by words like "time", "would" and "even". Many words ("movie", "phone", "food", "place", "service", "like", "really") appear in both lists because they are topic words from the three sources rather than sentiment words. "good" also appears among the negative words, which is mostly due to negated phrases such as "not good for the money".
- **Model comparison:** Logistic Regression (82% accuracy) performed slightly better than Linear SVM (81%). Both models are slightly biased towards predicting "Positive": recall is higher for the positive class (0.85 and 0.86) than for the negative class (0.79 and 0.76), and 62 negative sentences were misclassified as positive compared with 45 in the other direction.
- **Test sentences:** The model classified the first two sentences correctly but predicted "The movie was not that great" as Positive. Bag-of-Words treats each word independently and ignores word order, so the strongly positive word "great" outweighed the negation "not".

## Limitations and Possible Improvements
- Bag-of-Words ignores word order and context, so it struggles with negation and sarcasm.
- Using n-grams (e.g. `CountVectorizer(ngram_range=(1, 2))`) could capture phrases like "not great".
- Context-aware models such as transformers handle this kind of sentence much better and are explored in later labs.

## How to Run
1. Clone the repository and open the `Lab-01-Machine-Learning` folder.
2. Install the requirements:
   ```
   pip install pandas numpy nltk scikit-learn matplotlib seaborn
   ```
3. Open `notebook/lab01_sentiment_analysis.ipynb` in Jupyter or VS Code.
4. Select a Python kernel with the libraries above installed, then choose **Run All**. The data is read from `../data/`, so no extra download is needed.

## Conclusion
I built a sentiment classifier on 3,000 labelled sentences using text preprocessing, Bag-of-Words features and two traditional models. Logistic Regression achieved the best accuracy at 82%, just ahead of Linear SVM at 81%. The lab showed that simple word-count features work reasonably well on clear sentiment words, but fail on negation such as "not that great", which motivates the use of context-aware models like transformers.