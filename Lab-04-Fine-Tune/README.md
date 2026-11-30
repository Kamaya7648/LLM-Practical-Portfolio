# Lab 04: Fine-Tuning a Small Language Model with LoRA

**Module:** PUSL 3205 Large Language Models and Generative AI
**Status:** Completed

## Objective
Fine-tune a small, instruction-tuned language model on a specific domain using parameter-efficient fine-tuning (LoRA / QLoRA), then compare the original and fine-tuned models on the same questions, including questions that were not in the training data.

## Summary

| Item | Value |
|---|---|
| Base model | `Qwen/Qwen2.5-0.5B-Instruct` |
| Domain | Online store customer support (orders, deliveries, cancellations, refunds) |
| Dataset | `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (300 training pairs) |
| Method | QLoRA: 4-bit NF4 base model + LoRA adapters (PEFT), trained with TRL `SFTTrainer` |
| Trainable parameters | 8,798,208 of 502,830,976 (1.75%) |
| Hardware | NVIDIA Tesla T4 (about 15 GB), Google Colab |
| Training time | 5.3 minutes, 450 steps |
| Training loss | 1.87 (first step) to about 0.41 (average of last 20 steps) |
| Main result | Word-overlap F1 with the dataset answers rose from **0.259 to 0.498** on unseen questions |

## Tools and Libraries
Python, PyTorch 2.14.1 (CUDA 13.0), Hugging Face `transformers` 5.24.1, `datasets`, `peft` 0.22.0, `trl` 1.19.0, `accelerate`, `bitsandbytes`, Pandas, Matplotlib. Run in a Jupyter notebook on Google Colab.

## Folder Structure
```
Lab-04-Fine-Tune/
├── README.md
├── notebooks/
│   └── lab04_fine_tuning.ipynb
└── screenshots/
    ├── Figure 01[Task 02].png
    ├── Figure 02[Task 06- trainable params].png
    ├── Figure 03[Task 06- Loss curve].png
    ├── Figure 04[Task 06- training_summary].png
    ├── Figure 05[Task 08- Metrics].png
    ├── Dataset[Task 04].txt
    ├── Trainable_params[Task 06].txt
    └── Comparison[Task 07].txt
```

## Method

### 1. Install the libraries
Installed `transformers`, `datasets`, `peft`, `trl`, `accelerate` and `bitsandbytes` with pip. Colab reported a dependency warning between its pre-installed `cudf` package and the newer `pyarrow`, which does not affect this lab.

### 2. Check the GPU
![GPU check](screenshots/Figure%2001%5BTask%2002%5D.png)

- **What GPU is available?** An NVIDIA Tesla T4 with about 15 GB of memory (14.6 GB usable, driver 580.82.07, CUDA 13.0), provided by Google Colab. My own laptop has an NVIDIA GeForce RTX 4050 Laptop GPU with 6 GB, but I used Colab for the larger memory and to avoid installing the CUDA libraries locally.
- **Why is a GPU useful for LLM fine-tuning?** Training is mostly large matrix multiplications, which a GPU runs thousands at a time in parallel, while a CPU runs only a few. A GPU also has fast, dedicated memory to hold the model weights, activations, gradients and optimizer states. Memory is the main limit on model size, which is why LoRA and QLoRA, which reduce it, make fine-tuning possible on a single GPU.

### 3. Choose the model
I chose `Qwen/Qwen2.5-0.5B-Instruct`. It is small (about 0.5 billion parameters), already instruction-tuned with a chat template, a causal language model that fits TRL's supervised fine-tuning workflow, and supported by `transformers`, `peft` and `bitsandbytes`. It fits easily on the T4. I also considered `HuggingFaceTB/SmolLM2-360M-Instruct`, but chose Qwen for its extra capacity. The model was loaded in **4-bit NF4** precision with double quantisation.

### 4. Dataset
I used the public dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (CDLA-Sharing 1.0 license), which contains 26,872 customer-service questions (`instruction`) and answers (`response`) labelled with 11 categories and 27 intents.

| Step | Result |
|---|---|
| Kept categories | ORDER, DELIVERY, CANCEL, REFUND |
| Removed answers longer than 600 characters | 6,258 rows remained |
| Shuffled with a fixed seed (42) | |
| Training set | 300 question-and-answer pairs (the lab requires at least 30) |
| Held-out set | 6 pairs never used for training, plus 20 more for the metric comparison |

Each pair was converted to TRL's prompt-and-completion chat format, so the loss is calculated only on the assistant's answer and not on the question. The answers contain template tags such as `{{Order Number}}`, which a real system would fill in with customer data.

Dataset output: [Dataset[Task 04].txt](screenshots/Dataset%5BTask%2004%5D.txt)

### 5. LoRA configuration (PEFT)

| Setting | Value | Meaning |
|---|---|---|
| Rank `r` | 16 | Size of the low-rank adapter matrices |
| `lora_alpha` | 32 | Scaling factor for the adapter updates |
| `lora_dropout` | 0.05 | Dropout on the adapter inputs |
| Target modules | q, k, v, o, gate, up, down projections | Adapters added to all attention and feed-forward layers |

The base model's weights stay frozen and only the small adapters are trained: **8,798,208 of 502,830,976 parameters (1.75%)**. With QLoRA the frozen base model is stored in 4-bit, which cut peak GPU memory during training to only **0.9 GB**.

### 6. Fine-tuning with SFTTrainer

| Setting | Value |
|---|---|
| Epochs | 3 |
| Batch size / gradient accumulation | 2 / 1 |
| Total steps | 450 |
| Learning rate | 2e-4 with cosine decay |
| Warmup steps | 20 |
| Maximum sequence length | 512 tokens |
| Precision | Full float32 (`fp16=False`, `bf16=False`) |
| Training time | 5.3 minutes |
| Peak GPU memory | 0.9 GB |
| Saved adapter size | 44.5 MB |

![Trainable parameters](screenshots/Figure%2002%5BTask%2006-%20trainable%20params%5D.png)

Full output: [Trainable_params[Task 06].txt](screenshots/Trainable_params%5BTask%2006%5D.txt)

**Training loss**

| Metric | Value |
|---|---|
| First logged loss | 1.8736 |
| Last logged loss | 0.4301 |
| Average loss, last 20 steps | 0.4102 |
| Average loss, whole run | 0.7291 |

![Loss curve](screenshots/Figure%2003%5BTask%2006-%20Loss%20curve%5D.png)

![Training summary](screenshots/Figure%2004%5BTask%2006-%20training_summary%5D.png)

The loss fell from about 1.87 to about 0.4. It dropped quickly in the first 150 steps, more slowly up to about step 300, and then levelled off between roughly 0.3 and 0.5 in the third epoch. The curve is noisy because each step uses only 2 examples. The visible drops near steps 150 and 300 line up with the start of the second and third epochs, when the model sees the same examples again.

**Problems solved during training**
- `warmup_ratio` is no longer accepted by the installed version of `SFTConfig`, so I used `warmup_steps=20` instead.
- Mixed precision (`fp16=True`) failed on the T4 with a BFloat16 error, because the adapter weights were created in bfloat16, which the T4 does not support well. I trained in full float32 precision and cast the trainable LoRA weights to float32.
- `bitsandbytes` only worked after restarting the Colab session following the install.

## Results

### 7. Original vs fine-tuned model on the same questions
Both models were given exactly the same questions, using greedy decoding. The original model is the same network with the LoRA adapter switched off. The questions included 2 from the training data, 6 held-out questions from the same domain, one from a different topic, one out-of-domain question and one general-knowledge question.

Full output of both models: [Comparison[Task 07].txt](screenshots/Comparison%5BTask%2007%5D.txt)

| Type | Question | Original model | Fine-tuned model |
|---|---|---|---|
| Training data | How long does my order take to arrive? | Says it is an AI that cannot track orders and refers the user to the shipping company. | Answers as the store and asks for the `{{Order Number}}` or `{{Tracking Number}}`, almost the same as the dataset answer. |
| Training data | Can I order from `{{Delivery City}}`? | Misreads the question and says it has no delivery information. | Confirms the store ships to `{{Delivery City}}` and offers help. |
| Held-out | Check the withdrawal charges | Assumes a bank and gives generic steps for a bank website. | Opens with "Definitely!" like the dataset and offers to help. |
| Held-out | Add something to order `{{Order Number}}` | Offers help but treats it as a programming task. | Opens with "Thank you for reaching out!" and asks which item to add. |
| Held-out | Get a refund of my money | Asks for transaction details. | Asks for the same details in the dataset's empathetic style. |
| Held-out | Show the termination charge | Says it is Qwen with no access to Alibaba Cloud charges. | Acts as the store's agent and offers to check. |
| Held-out | Reimbursing `{{Refund Amount}}` dollars | Says it is not a refund system and declines. | Gives a support-style reply and asks about the transaction. |
| Held-out | A request containing profanity about changing a purchase | Refuses in one line. | Stays polite and helpful and asks what to change, like the dataset. |
| Different topic | How do I reset my account password? | Says it cannot give instructions. | Acts as a support agent and asks for an email address, but gives no steps. |
| Out of domain | Recommend a laptop for programming | Gives a useful list of specifications. | Asks what the user wants and gives no recommendation. |
| General knowledge | Capital of France | "The capital of France is Paris." | Correct, but wrapped in a support-style greeting with extra detail. |

### 8. Measured comparison on 20 unseen questions

| Measure | Original model | Fine-tuned model |
|---|---|---|
| Average answer length (words) | 61.8 | 67.7 |
| Answers using `{{...}}` template tags (%) | 5.0 | 60.0 |
| Word-overlap F1 with the dataset answer | 0.259 | 0.498 |

![Metrics](screenshots/Figure%2005%5BTask%2008-%20Metrics%5D.png)

## Observations
- **Template style:** the share of answers using the dataset's `{{...}}` tags rose from 5% to 60%, so the fine-tuned model learned the structure of the dataset's answers, not only the topic.
- **Closeness to the dataset:** word-overlap F1 almost doubled (0.259 to 0.498) on questions the model was never trained on, while the answer length barely changed. The improvement comes from content and style, not from longer answers.
- **Role and tone:** the original model answered as a general assistant ("as an AI language model", "I am Qwen") and often said it could not help. The fine-tuned model took on the role of a company support agent, with polite and empathetic wording.
- **Task understanding:** the original model misread several requests (as a bank, a coding task or a cloud provider). The fine-tuned model understood them as order, delivery and refund requests.
- **Rude input:** the original model refused the message containing profanity, while the fine-tuned model stayed calm and helpful, as in the dataset. Fine-tuning can change refusal behaviour, which is useful here but would need checking in a real product.
- **Outside the domain:** the fine-tuned model used the support style on the password question without giving real steps, and asked for details instead of recommending a laptop, while the original model gave useful advice. This is a loss of general helpfulness.
- **General knowledge:** the fine-tuned model still answered "Paris" correctly, so basic knowledge was not forgotten, but it added a support-style greeting.
- **Pretending to have access:** the fine-tuned model asks for account details and offers to "check" things, even though it is not connected to any system. It imitates the training answers, so a real deployment would need to connect it to actual order data, for example with retrieval or tools.

## Limitations
- Only 300 training examples and one short training run were used, so the results are indicative, not conclusive.
- Only 20 questions were measured and 11 were inspected by hand. The held-out questions are paraphrases within the same domain, so part of the gain reflects familiarity with the dataset's phrasing.
- Word-overlap F1 measures wording, not correctness or helpfulness, and part of the increase comes from reproducing the dataset's template wording.
- Greedy decoding gives one answer per question, so results could differ with sampling.
- The training loss is measured on the training data only, without a separate validation loss.

## How to Run
1. Open `notebooks/lab04_fine_tuning.ipynb` in Google Colab.
2. Select **Runtime → Change runtime type → T4 GPU**.
3. Run the install cell, then **Runtime → Restart session** so that `bitsandbytes` loads correctly.
4. Run the remaining cells in order. The model and dataset download from Hugging Face, so no files need to be added.
5. Training takes about 5 minutes on a T4. The LoRA adapter is saved to `qwen-lora-support-adapter/`.

## Conclusion
QLoRA fine-tuning trained only 1.75% of the parameters of Qwen2.5-0.5B-Instruct (8.8 million of 502.8 million), using 0.9 GB of GPU memory and 5.3 minutes of training, yet it clearly changed the model's behaviour. The fine-tuned model answered in the customer-support style of the dataset, understood order, delivery and refund requests that the original model misread or refused, and matched the reference answers much more closely (F1 0.498 against 0.259). The trade-offs were a support-agent tone on unrelated questions, less useful advice outside the domain, and answers that imply access to systems the model does not have. More varied data, a validation set and a human check of answer quality would be the next steps.