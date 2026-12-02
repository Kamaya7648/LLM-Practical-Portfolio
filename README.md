# LLM Practical Portfolio

**Module:** PUSL 3205 Large Language Models and Generative AI
**Student name:** Sandani Kamaya Kapugamage
**Student ID:** 10965245(35489)
**Module leader:** Thilini Bakmeedeniya
**Submission date:** 03-12-2026

## Overview
This repository is my practical portfolio for PUSL 3205. It contains six lab sheets that build up from traditional machine learning to modern LLM systems: sentiment analysis with classic ML, using an LLM as a product-design partner, building a Transformer from scratch, fine-tuning an instruction model with LoRA, building a Retrieval-Augmented Generation (RAG) system, and creating tool-using AI agents. Each lab folder has its own README with the method, results, screenshots and observations.

## Labs at a Glance

| Lab | Topic | What I built | Key result |
|---|---|---|---|
| [01](Lab-01-Machine-Learning/) | Traditional machine learning | Sentiment classifier on 3,000 Amazon, IMDB and Yelp sentences using text preprocessing, Bag-of-Words, Logistic Regression and Linear SVM | Logistic Regression reached **82% accuracy** (SVM 81%); negation such as "not that great" was misclassified |
| [02](Lab-02-LLM-Everyday-Life/) | AI in everyday challenges | **ReLoop**, a campus app for borrowing reusable cups and food boxes with Eco Points, challenges and tiered rewards, designed with an LLM as a product partner | Four-screen visual prototype, an 8-slide presentation, and a design changed after the LLM criticised my points idea |
| [03](Lab-03-Tiny-Transformer/) | Tiny Transformer language model | Character-level Transformer trained from scratch on 27,000 TinyStories, with experiments on layers, heads and epochs and a Gradio chat window | Validation perplexity **4.73** (random guess: 100); 4 layers gave the best result (4.47) |
| [04](Lab-04-Fine-Tune/) | Fine-tuning with LoRA | QLoRA fine-tuning of Qwen2.5-0.5B-Instruct on 300 customer-support Q&A pairs with PEFT and TRL on a Colab T4 GPU | Only **1.75%** of parameters trained; word-overlap F1 with reference answers rose from **0.259 to 0.498** |
| [05](Lab-05-RAG-Pipeline/) | Retrieval-Augmented Generation | Local RAG system over the NSBM Computing Awards Handbook with LangChain, Ollama, ChromaDB and a Streamlit chat app supporting multiple uploaded PDFs | Correct, cited answers to handbook questions and a correct "not found" for questions outside the documents |
| [06](Lab-06-AI-Agents/) | Tool-using AI agents | Agents with a calculator and five desktop tools, SQLite memory, a RAG search tool and Google Calendar tools (Parts A to D) | All six Part A tools worked; memory survived a restart; real calendar events created from requests like "tomorrow at 3pm" |

## Skills Developed
- **Data and NLP basics:** text cleaning, Bag-of-Words features, train/test splits, accuracy, precision, recall, F1 and confusion matrices.
- **Transformer internals:** tokenization, embeddings, positional encoding, masked self-attention, residual connections, loss and perplexity.
- **Fine-tuning:** LoRA and QLoRA, 4-bit quantisation, supervised fine-tuning with TRL, and comparing a model before and after training.
- **RAG:** document loading, chunking, embeddings, vector search with ChromaDB, grounded answers with sources.
- **Agents:** tool calling, agent loops, persistent memory, using RAG as a tool, and connecting to a real API with OAuth.
- **Working with LLMs:** using an LLM as a critical design partner, checking its output, and recognising its limitations.
- **Engineering practice:** Jupyter in VS Code, Google Colab GPUs, local models with Ollama, Git and GitHub, and documenting work clearly.

## Tools and Environment

| Area | Tools |
|---|---|
| Languages and notebooks | Python, Jupyter Notebook (VS Code), Google Colab |
| Machine learning | scikit-learn, NLTK, Pandas, NumPy, Matplotlib, Seaborn |
| Deep learning and LLMs | PyTorch, Hugging Face `transformers`, `datasets`, `peft`, `trl`, `bitsandbytes`, `accelerate` |
| Local models and RAG | Ollama (Llama 3.2 3B, Qwen3 Embedding 0.6B), LangChain, ChromaDB, PyMuPDF |
| Interfaces and APIs | Streamlit, Gradio, Google Calendar API |
| Hardware | NVIDIA RTX 4050 Laptop GPU (6 GB) locally; NVIDIA Tesla T4 (about 15 GB) on Colab |

## Repository Structure
```
LLM-Practical-Portfolio/
├── README.md
├── Final-Reflection.md
├── Student Declaration of AI Tool use in this Assessment .pdf
├── Lab-01-Machine-Learning/      notebook, data, screenshots
├── Lab-02-LLM-Everyday-Life/     group-activity, Presentation, Prototype, screenshots
├── Lab-03-Tiny-Transformer/      notebooks, results
├── Lab-04-Fine-Tune/             notebooks, screenshots
├── Lab-05-RAG-Pipeline/          Python scripts, data, screenshots
└── Lab-06-AI-Agents/             Python scripts, data, screenshots
```

## How to Run the Labs
Each lab's README has its own setup and run instructions. In short:
- **Labs 01 and 03:** open the notebook in Jupyter or VS Code and choose **Run All**.
- **Lab 02:** open `group-activity/prototype-mockup.html` in a browser; the presentation is in `Presentation/`.
- **Lab 04:** open the notebook in Google Colab with a T4 GPU.
- **Labs 05 and 06:** install Ollama and the Python requirements, then run the scripts from each lab folder. Lab 06 Part D needs your own Google `credentials.json`, which is not included in this repository.

## Final Reflection
My reflection on the portfolio, including what I learned, the challenges I faced and how I used AI, is in [Final-Reflection.md](Final-Reflection.md).

## Declaration of AI Tool Use
Generative AI tools were used in preparing this portfolio. My signed declaration, including the categories of use, details of how AI was used and my acknowledgement of responsibility for the work, is in [Student Declaration of AI Tool use in this Assessment .pdf](Student%20Declaration%20of%20AI%20Tool%20use%20in%20this%20Assessment%20.pdf).