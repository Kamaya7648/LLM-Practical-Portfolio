# Final Reflection

**Module:** PUSL 3205 Large Language Models and Generative AI
**Student name:** Sandani Kamaya Kapugamage
**Student ID:**10965245(35489)
**Date:** 02-12-2026

## Introduction
This portfolio took me from traditional machine learning to building and using modern LLM systems. Across six lab sheets I trained a sentiment classifier, designed a product with an LLM as my partner, built a small Transformer from scratch, fine-tuned an instruction model, built a RAG system over university documents, and created AI agents that use tools. This reflection looks back on what I did, what I found most interesting and most difficult, what I learned, and how I used AI along the way.

## What I Did in Each Lab

| Lab | What I did | What it taught me |
|---|---|---|
| **01: Machine Learning** | Built a sentiment classifier with text preprocessing, Bag-of-Words, Logistic Regression and Linear SVM (82% accuracy) | Simple word-count models work well on clear sentiment words, but fail on negation such as "not that great", because they ignore word order |
| **02: LLM in Everyday Life** | Designed ReLoop, a campus app that makes reusing cups and food boxes easy and rewarding, with an LLM as my product-development partner | How to use an LLM to explore a problem, generate and score ideas, and critique a design, and why its suggestions need to be judged, not just accepted |
| **03: Tiny Transformer** | Built and trained a character-level Transformer on TinyStories and experimented with layers, heads and epochs (perplexity 4.73) | How embeddings, positional encoding and masked self-attention work, and how much model size and training time affect the quality of generated text |
| **04: Fine-Tuning** | Fine-tuned Qwen2.5-0.5B-Instruct with QLoRA on customer-support data, training only 1.75% of its parameters | How fine-tuning changes the way an LLM behaves: the model took on the style and structure of the training answers, but also became less helpful outside that domain |
| **05: RAG Pipeline** | Built a local RAG system over the university handbook, with a chat app that accepts several uploaded PDFs | How retrieval grounds an LLM's answers in real documents and lets it say "I don't know", and how much the results depend on chunking and document quality |
| **06: AI Agents** | Built agents with desktop tools, SQLite memory, RAG search and Google Calendar tools (Parts A to D) | How an LLM decides which tool to call, and how tools give it abilities it does not have on its own, such as memory, arithmetic and access to real services |

## The Most Interesting Lab: Lab 02
I found Lab Sheet 2 the most interesting because it dealt with a real-life problem: students using single-use plastic even when they want to be greener. I had to suggest a solution that would keep users, including myself, entertained while protecting the environment. It was enjoyable because I had to explore what makes users more engaged and entertained, which led to my own ideas for ReLoop: a Challenges page with games about pollution, points for photo proof of green actions, and rewards at popular places once students reach 500 points.

The most valuable moment was when the LLM criticised one of my ideas. It pointed out that giving points for photographing plastic in a bin could end up rewarding students for using more plastic, and that a penalty for littering would be hard to enforce. I kept the parts I believed in but changed the design so that reuse earns more than recycling, removed the penalty, and added an early reward. This showed me that an LLM is most useful when it challenges my thinking, not when it simply agrees.

## The Hardest Part: Lab 04
The hardest part of the portfolio was Lab Sheet 4, which I completed in Google Colab. The runtime kept changing and resetting, so I constantly had to restart the session and run all the cells again; otherwise new cells would fail because earlier imports, variables and even installed libraries had been lost. Running the cells also took a long time, because loading the model and training on the dataset was slow. Even so, it was satisfying in the end, because I got the results and learned a lot more about LLMs.

### Other technical challenges I worked through

| Lab | Challenge | How it was solved |
|---|---|---|
| 01 | The notebook could not find the dataset files | Used relative paths (`../data/`) because the notebook and data were in different folders |
| 03 | An OpenMP error when importing PyTorch in Anaconda on Windows | Set the `KMP_DUPLICATE_LIB_OK` environment variable before importing PyTorch |
| 03 | The generated stories made little sense | Added top-k sampling, a lower temperature and capitalised prompts, which improved readability |
| 04 | `bitsandbytes` would not load, and training failed with a BFloat16 error on the T4 | Restarted the session after installing, and trained in full float32 precision |
| 04 | The training settings rejected `warmup_ratio` in the newer library version | Replaced it with `warmup_steps` |
| 06 | Google Calendar access failed with an expired token and then an "access blocked" error | Deleted the old token, added my account as a test user, and turned on two-step verification |

## What I Learned
The three most important things I learned were about **RAG**, **agents** and **fine-tuning**:
- **RAG:** a language model does not need to know everything itself. By retrieving the right passages from documents and giving them to the model, it can answer accurately about information it was never trained on, show where the answer came from, and admit when the documents do not contain the answer.
- **Agents:** an LLM becomes far more capable when it can use tools. It can choose a tool, read the result and decide what to do next, which lets it do arithmetic reliably, remember past conversations and act on real services such as a calendar.
- **Fine-tuning:** fine-tuning changes how an LLM behaves. Training a small adapter on 300 examples changed the model's tone, structure and understanding of the domain, but it also showed side effects, such as answering unrelated questions in the same style.

Building the Tiny Transformer in Lab 03 also helped me understand what happens inside these models, which made the later labs on fine-tuning, RAG and agents much easier to follow.

## Using AI to Complete the Labs
AI helped a lot in making the tasks easier. It taught me which tasks needed to be done first and what was needed before completing each task. It saved time that I would otherwise have spent worrying about how to do something, and instead gave me more courage to attempt it. AI also taught me many newer things related to the topics we were working on.

Using AI also taught me to check its output. It was not always right: the prototype it generated had text hidden behind decorative shapes and a fixed date, some library settings it suggested had changed in newer versions, and some of its estimates were based on assumptions rather than data. I had to test, spot problems and ask for corrections, and I made the final decisions on the design and the content myself. Full details of how AI was used are in my signed declaration, [Student Declaration of AI Tool use in this Assessment .pdf](Student%20Declaration%20of%20AI%20Tool%20use%20in%20this%20Assessment%20.pdf).

## Looking Ahead
The concept from Lab Sheet 2 was very insightful, and I may use it in the future, as it could help protect the environment. Working on it gave me several views on how a product like ReLoop could be beneficial in the future, both for students and for reducing plastic waste on campuses.

## Conclusion
This portfolio gave me practical experience across the full range of LLM work, from training models to building systems that use them. I enjoyed most the lab where I could apply AI to a real problem, I learned the most from the labs where things went wrong and had to be fixed, and I now understand how RAG, agents and fine-tuning each extend what a language model can do.