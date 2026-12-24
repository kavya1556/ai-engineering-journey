Day 3: Inside an LLM — How Large Language Models Work


1. The 4 Internal Steps of an LLM

1. Tokenization (Text -> Number IDs):
	• A Tokenizer chops text into sub-word chunks called Tokens and assigns each chunk an integer ID.
	• Common words stay whole ("hello"); complex words split into root parts ("unbelievable" -> ["un", "believ", "able"]).
	• Code takes more tokens than plain English because brackets, colons, and spaces are counted separately.
2. Vector Embeddings (Number IDs -> Meaning):
	• Converts each Token ID into a long list of decimal numbers (Vector).
	• Words with similar meanings are placed close together in math space (e.g., "King" and "Queen" sit near each other).
3. Transformer & Self-Attention (Understanding Context):
	• Self-Attention allows every word in a sentence to look at all surrounding words simultaneously to understand context (e.g., "river bank" vs. "money bank").
4. Decoding & Sampling (Picking the Next Word):
	• The model calculates probability percentages for the next possible word.
	• Temperature (0.0 - 2.0): 0.0 always picks the safest, #1 most likely word; 1.0+ increases creativity and randomness.
	• Top-K: Limits choices to the top K most likely words.
	• Top-P: Limits choices to the smallest set of top words whose combined probability reaches P% (e.g., 0.90).

2. Interview Check (Fresher Questions)

• Q: Why do LLMs struggle with counting letters inside a single word?
	• A: Because of sub-word tokenization—the model sees integer IDs for whole word chunks rather than individual letters.
• Q: What is Self-Attention in simple words?
	• A: It is the mechanism inside a Transformer that lets every word look at other words in the sentence to figure out context and meaning.