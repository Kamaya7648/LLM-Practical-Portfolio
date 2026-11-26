# Lab 03: Developing a Tiny Transformer Language Model

**Module:** PUSL 3205 Large Language Models and Generative AI
**Status:** Completed

## Objective
Build, train, evaluate and save a small decoder-style Transformer language model from scratch in PyTorch, then use it to generate children's stories. The lab covers next-token prediction, the main Transformer components, loss and perplexity, and the effect of model settings on results.

## Dataset
**TinyStories** (`roneneldan/TinyStories` on Hugging Face), a collection of short, simple stories written with a child's vocabulary.

- The first **30,000 stories** of the training split were streamed (no full download), shuffled and split **90% / 10%** into **27,000 training** and **3,000 validation** stories.
- Story length: mean **889 characters** (median 782), minimum 205, maximum 4,159, with about 9.4 paragraphs per story on average.
- Tokenization is **character level**: every unique character gets an integer ID, giving a vocabulary of **100** characters.
- After encoding, the training text has **24,018,869** tokens and the validation text has **2,664,692** tokens.

![Dataset exploration](<results/Figure 01[Task 01 - Exploring the dataset].png>)
![Dataset visualization](<results/Figure 02[Task 01- graph].png>)

## Tools and Libraries
Python, PyTorch, Hugging Face `datasets`, NumPy, Pandas, Matplotlib, Gradio. Run in Jupyter Notebook inside VS Code.

## Folder Structure
```
Lab-03-Tiny-Transformer/
├── README.md
├── notebooks/
│   ├── .gradio/
│   ├── .gitkeep
│   └── lab03_tiny_transformer.ipynb
└── results/
    ├── Figure 01[Task 01 - Exploring the dataset].png
    ├── Figure 02[Task 01- graph].png
    ├── Figure 03[Task 02 - Preprocessing text].png
    ├── Figure 04[Task 03].png
    ├── Figure 05[Task 05].png
    ├── Figure 06[Task 06].png
    ├── Figure 07[Task 07 - loss_curves].png
    ├── Figure 08[Task 08].png
    ├── Figure 09[Task 09].png
    ├── Figure 10[Task 10 - experiment_comparison].png
    ├── Figure 11[Chat Window].png
    ├── Task 09[Results].txt
    ├── Task 10[Results 1].txt
    ├── Task 10[Results 2].txt
    ├── Task 11[Result].txt
    └── tiny_transformer.pt
```

## Methodology

| Task | What I did |
|---|---|
| 1. Load the dataset | Streamed 30,000 TinyStories, displayed sample stories and examined story length and paragraph structure with a histogram. |
| 2. Preprocess | Joined stories into one text per split and built a character-level vocabulary with `encode` and `decode` functions. |
| 3. Training data | Sampled random windows of 64 characters (`x`) and the same windows shifted by one character (`y`), so every position predicts the next character. Batch size 32. |
| 4. Architecture | Built the model from token embeddings, positional embeddings, a stack of Transformer layers with a causal mask, and a linear output head. |
| 5. Initialize | Created the model, cross-entropy loss and the AdamW optimizer (learning rate 1e-3). |
| 6. Train | Forward pass, cross-entropy loss, backpropagation and parameter update, for 15 epochs of 100 steps each. |
| 7. Monitor | Recorded training and validation loss every epoch and plotted the curves. |
| 8. Evaluate | Calculated validation loss and perplexity on 20 validation batches. |
| 9. Generate | Generated text from the prompt "Once upon a time" at different temperatures. |
| 10. Experiment | Changed the number of layers, attention heads and epochs, and compared loss, perplexity and generated text. |
| 11. Save | Saved the model weights, configuration and character vocabulary in one checkpoint file and tested loading it back. |

## Model Architecture

| Required component | Where it is in the model |
|---|---|
| Token embeddings | `nn.Embedding(vocab_size, d_model)` |
| Positional embeddings | `nn.Embedding(block_size, d_model)`, added to the token embeddings |
| Masked multi-head self-attention | Inside each `nn.TransformerEncoderLayer`, with an upper-triangular boolean mask so a position cannot see future characters |
| Feed-forward layers | Two linear layers (64 to 128 to 64) with a GELU activation inside each layer |
| Residual connections and layer normalization | Applied around the attention and feed-forward sublayers in every layer (`norm1` and `norm2`) |
| Output head | `nn.Linear(d_model, vocab_size)` giving a score for every possible next character |

**Baseline configuration**

| Setting | Value |
|---|---|
| Embedding size (`d_model`) | 64 |
| Layers / attention heads | 2 / 2 |
| Feed-forward size | 128 |
| Context length (`block_size`) | 64 characters |
| Dropout | 0.0 |
| Parameters | 83,940 |

![Model summary](<results/Figure 05[Task 05].png>)

## Results

### Training and validation loss
![Loss curves](<results/Figure 07[Task 07 - loss_curves].png>)

| Metric | Value |
|---|---|
| Training loss, epoch 15 | 1.585 |
| Validation loss, epoch 15 | 1.600 |
| Validation loss after training (20 batches) | 1.5537 |
| Validation perplexity | 4.73 |
| Random-guess perplexity (= vocabulary size) | 100 |

> The epoch-15 losses come from the baseline run recorded in the Task 10 experiments, and the 20-batch evaluation comes from the first training run. They differ slightly because the training and validation batches are sampled randomly.

Perplexity is the exponential of the cross-entropy loss. It can be read as roughly how many characters the model is hesitating between at each step. A perplexity of 4.73 against a random-guess value of 100 shows the model has learned real structure in the text.

**Observations**
- Validation loss falls steadily from 2.54 in epoch 1 to about 1.6 by epoch 13 and then flattens.
- Training loss starts above validation loss because it is averaged over the whole epoch while the model is still improving, whereas validation is measured at the end of the epoch.
- By epoch 15 the two are close (1.585 and 1.600), so the model is not overfitting.

### Generated stories
Prompt: `Once upon a time` (first ~200 characters of each output)

| Temperature | Output |
|---|---|
| 0.3 | `Once upon a time, the boy was and sad a big fello the sad a beg on the care was so her was and had her mom and sad and was a big was and the the good and for and saw the day and and sad.` |
| 0.7 | `Once upon a time outifted to becives was to the her treat to pon and gether gon to said, "The is her maded fun. He was was very canted in the to one down the go yelloor. It but and saftle to ree flored it` |
| 1.2 | `Once upon a time his grised eat dring wiced cone. He craike's name." / He prise krindbe it. Ben, therrind. She gots alch on ew but gave. / Befor. Sh they making in sad had his dod you ary by with smethis fureg` |

Using temperature 0.5 with top-k sampling (k = 20) gave a more readable result:
`Once upon a time find with friend the startice. She can to on her friends. The but it ask in the fill the was and says and Ben`

![Generated story](<results/Figure 09[Task 09].png>)

**Observations**
- The model learned the surface style of the stories: sentence-like rhythm, capital letters after full stops, quotation marks, character names such as "Ben", and common words such as "said", "she", "the" and "friends".
- It does not form a coherent plot, and it invents or misspells many words. A model with only about 84,000 parameters that predicts one character at a time and sees just 64 characters of context cannot keep a story together.
- **Low temperature (0.3)** gave mostly real words but got stuck repeating common ones ("was and sad ... the the ... and and"). **High temperature (1.2)** gave the most varied but least readable text, with many invented words. **Around 0.5 to 0.7 with top-k** gave the best balance.
- Typing the prompt in lowercase ("once upon a time") in the chat window gave noticeably worse text than the capitalised form the stories actually start with, because it moves the input away from the training data.

### Experiments with model settings
Same data, seed (42) and learning rate for every run, changing one setting at a time.

| Setting | Parameters | Val loss | Perplexity |
|---|---|---|---|
| Baseline: 2 layers, 2 heads, 15 epochs | 83,940 | 1.5768 | 4.84 |
| 1 layer, 2 heads, 15 epochs | 50,468 | 1.6687 | 5.31 |
| 4 layers, 2 heads, 15 epochs | 150,884 | 1.4964 | 4.47 |
| 2 layers, 4 heads, 15 epochs | 83,940 | 1.5824 | 4.87 |
| 2 layers, 2 heads, 5 epochs | 83,940 | 2.0448 | 7.73 |

![Experiment comparison](<results/Figure 10[Task 10 - experiment_comparison].png>)

**Observations**
- **Layers:** more layers gave a lower loss each time. Going from 1 to 2 layers reduced validation loss by about 0.09 (perplexity 5.31 to 4.84), and going from 2 to 4 layers reduced it by about 0.08 (4.84 to 4.47). The 4-layer model was the best, but it has about 80% more parameters than the baseline and needs more computation per step.
- **Attention heads:** going from 2 to 4 heads made almost no difference (1.5768 compared with 1.5824, a gap well within the noise of a 20-batch estimate). The parameter count is identical because the heads split the same 64 dimensions instead of adding capacity, so each head only gets a smaller 16-dimensional slice.
- **Epochs:** training for only 5 epochs left the model much worse (loss 2.04, perplexity 7.73) than 15 epochs (1.58, 4.84). The loss was still falling quickly after 5 epochs and only flattened around epochs 13 to 15, so longer training would help the smaller models more than extra heads.
- **Generated text:** the deeper models gave slightly more word-like output, but all of them still produce invented words, so scale matters more than any single setting.

### Improving the text quality
- **Sampling (done):** adding top-k sampling and a moderate temperature of 0.5 improved readability without any retraining.
- **Larger model (optional extension):** the next steps would be a larger embedding size and more layers, a longer context, dropout, learning-rate warmup with decay, gradient clipping, more training epochs, or a subword tokenizer such as BPE instead of characters.

## Saved Model
The checkpoint `results/tiny_transformer.pt` stores the model weights, the configuration and the character vocabulary, so it can be loaded without retraining:

```python
ckpt = torch.load("results/tiny_transformer.pt", map_location=device)
model = TinyTransformer(**ckpt["config"]).to(device)
model.load_state_dict(ckpt["model_state_dict"])
model.eval()
```

## Optional: Gradio Chat Window
A chat interface built with `gr.ChatInterface` lets a user type a story opening and receive the model's continuation. It capitalises the first letter of the prompt, to match how the stories start, and samples with temperature 0.5 and top-k 20. Launch it from the last cells of the notebook; it opens at a local link such as `http://127.0.0.1:7860`.

![Gradio chat](<results/Figure 11[Chat Window].png>)

## Discussion: Mechanisms That Improve Performance
- **Causal (masked) self-attention:** the mask stops the model looking at future characters, so training matches generation, and attention lets each character use relevant earlier context.
- **Multi-head attention:** several heads can attend to different patterns at the same time, such as recent letters and word or sentence boundaries.
- **Positional embeddings:** attention has no sense of order by itself, so position vectors tell the model where each character is.
- **Residual connections and layer normalization:** they keep gradients flowing and make deeper models train stably, which is why stacking more layers kept lowering the loss.
- **Feed-forward layers with GELU:** add non-linear processing after attention at each position.
- **Optimization:** AdamW with weight decay is the standard choice, and gradient clipping and a learning-rate warmup and decay would make training faster and more stable.
- **Dropout:** reduces overfitting when the dataset is small. It was set to 0 here because the training and validation losses stayed close.
- **Sampling:** temperature and top-k control the balance between safe and creative text without any retraining.
- **Scale:** more data, more parameters, longer context and a subword tokenizer would improve the text most, but they cost more compute.

## Limitations
- Character-level tokenization means the model must learn spelling from scratch, so it makes spelling mistakes.
- The model is tiny, was trained for only 1,500 steps and sees 64 characters at a time, so it cannot keep a plot or a character consistent over several sentences.
- Validation loss is estimated on a small number of random batches, so results vary slightly between runs. Differences of about 0.01 (such as between 2 and 4 heads) should not be treated as meaningful.

## How to Run
1. Clone the repository and open the `Lab-03-Tiny-Transformer` folder.
2. Install the requirements:
   ```
   pip install torch datasets matplotlib gradio pandas
   ```
3. Open `notebooks/lab03_tiny_transformer.ipynb` in VS Code or Jupyter and select a Python kernel with those packages.
4. On Windows with Anaconda, the first cell sets `KMP_DUPLICATE_LIB_OK` to avoid an OpenMP library clash. Keep it before `import torch`.
5. Choose **Run All**. The dataset streams from Hugging Face, so an internet connection is needed, and no data files are stored in the repository.

## Conclusion
I built a small Transformer language model from scratch and trained it on 27,000 TinyStories at the character level. The baseline model (83,940 parameters) reached a validation loss of about 1.55 and a perplexity of 4.73, compared with 100 for random guessing, so it clearly learned the structure of the text. Adding layers gave the most consistent improvement (4 layers reached a perplexity of 4.47), the number of attention heads made almost no difference at this size, and training for longer mattered a lot. The generated stories copy the style of the dataset but contain invented words and no real plot, which shows the limits of a tiny character-level model and why larger models and subword tokenizers are used in practice.
