# Day 09 – Document Chunking and Embeddings

## Objective

Understand document chunking, text embeddings and cosine similarity using LangChain and Hugging Face. Prepare StudyBuddy's knowledge base for future semantic search and Retrieval-Augmented Generation (RAG).

## 1. Key Concepts Learned

### Document Chunking

Document chunking is the process of dividing large documents into smaller, manageable pieces of text called chunks.

Why do we split documents?

- Smaller chunks are easier to process.
- Relevant information can be retrieved efficiently.
- Smaller text sections can fit into an LLM's context window.
- Chunk overlap helps preserve context between neighbouring chunks.

### RecursiveCharacterTextSplitter

Learned how LangChain's `RecursiveCharacterTextSplitter` divides documents using natural text boundaries. It attempts to split text at larger boundaries first and uses smaller boundaries when necessary.

### Chunk Size and Overlap

- Chunk size determines the target maximum size of each chunk.
- Chunk overlap determines how much text is repeated between consecutive chunks.

### Embeddings

Embeddings are numerical representations of text that capture semantic meaning. Sentences with similar meanings generally produce more similar embedding vectors.

Explored the Hugging Face model:

`sentence-transformers/all-MiniLM-L6-v2`

### Cosine Similarity

Cosine similarity measures how similar two embedding vectors are based on their direction. Higher scores generally indicate greater semantic similarity, while lower or negative scores indicate less similarity.

## 2. Practical Challenge – Document Chunking

Loaded documents from the `data/` folder using the existing `load_all()` function.

**Original documents/pages loaded: 46**

Tested three different chunk sizes with 20% overlap.

### Experimental Results

| Chunk Size | Chunk Overlap | Total Chunks |
|---|---|---|
| 300 | 60 | 464 |
| 1000 | 200 | 147 |
| 2000 | 400 | 81 |

### Observations

- A chunk size of 300 generated 464 chunks.
- A chunk size of 1000 generated 147 chunks.
- A chunk size of 2000 generated 81 chunks.
- Smaller chunk sizes generated more chunks.
- Larger chunk sizes generated fewer chunks.
- Overlap helped maintain context between consecutive chunks.

### Sentence Boundary Observations

The initial chunk-ending check returned `False` for the inspected chunks because the extracted PDF content contained headings, page headers and table-of-contents entries.

This demonstrated that checking only for sentence-ending punctuation is not sufficient to determine whether a chunk contains a complete sentence.

## 3. My Chosen Chunk Size

**Chosen chunk size: 1000 characters**

**Chunk overlap: 200 characters**

### Reason for Choosing

I selected 1000 characters with 200 characters of overlap because it provides a practical balance between chunk size, context preservation and the total number of chunks generated.

It also produces fewer chunks than the 300-character configuration while keeping the text sections manageable for future semantic search.

## 4. Practical Challenge – Embeddings and Similarity

Explored text embeddings using the Hugging Face model:

`sentence-transformers/all-MiniLM-L6-v2`

The experiment used six sentences:

- Three sentences related to Artificial Intelligence.
- Three sentences related to unrelated topics such as taxation, football and cooking.

Generated numerical embedding vectors and calculated cosine similarity for every unique sentence pair.

### Similarity Score Results

| Pair | Sentence 1 | Sentence 2 | Similarity |
|---|---|---|---:|
| 1 | AI enables intelligent tasks | Machine learning learns from data | 0.6758 |
| 2 | AI enables intelligent tasks | Deep learning uses neural networks | 0.4760 |
| 3 | AI enables intelligent tasks | Government tax filing deadlines | 0.0389 |
| 4 | AI enables intelligent tasks | Football players train for matches | 0.1703 |
| 5 | AI enables intelligent tasks | Cooking requires ingredients | 0.1381 |
| 6 | Machine learning learns from data | Deep learning uses neural networks | 0.5151 |
| 7 | Machine learning learns from data | Government tax filing deadlines | 0.0347 |
| 8 | Machine learning learns from data | Football players train for matches | 0.1561 |
| 9 | Machine learning learns from data | Cooking requires ingredients | 0.1142 |
| 10 | Deep learning uses neural networks | Government tax filing deadlines | -0.0266 |
| 11 | Deep learning uses neural networks | Football players train for matches | 0.1045 |
| 12 | Deep learning uses neural networks | Cooking requires ingredients | 0.1142 |
| 13 | Government tax filing deadlines | Football players train for matches | -0.0343 |
| 14 | Government tax filing deadlines | Cooking requires ingredients | -0.0408 |
| 15 | Football players train for matches | Cooking requires ingredients | 0.0316 |

*Note: Sentence descriptions are shortened for readability. Scores are the actual cosine similarity results from the experiment.*

### Observations

- The highest similarity score was **0.6758**, between the Artificial Intelligence and Machine Learning sentences.
- The similarity between Machine Learning and Deep Learning was **0.5151**, showing a meaningful relationship between these concepts.
- AI-related sentences generally showed higher similarity scores compared to unrelated topics.
- Unrelated sentences generally produced scores closer to zero or negative values.
- The lowest similarity score was **-0.0408**, between the taxation and cooking sentences.
- Cosine similarity helps identify relationships between sentences based on their semantic meaning rather than just matching individual words.

### Surprising Observation

The similarity between the Artificial Intelligence sentence and the football training sentence was **0.1703**, which was higher than some other unrelated sentence pairs.

This demonstrated that embedding models may identify some shared language patterns or contextual relationships even when two sentences belong to different topics.

It also helped me understand that cosine similarity is not a perfect measure of meaning and should be interpreted in context.

## 5. StudyBuddy Project Implementation

### New File: `studybuddy/kb.py`

Created a knowledge-base utility module containing two functions.

**1. `split_docs(docs)`**

- Accepts loaded LangChain documents.
- Uses `RecursiveCharacterTextSplitter`.
- Splits documents into smaller chunks.
- Supports configurable chunk size and overlap.
- Preserves document metadata in the resulting chunks.

**2. `get_embeddings()`**

- Uses Hugging Face sentence-transformers.
- Loads `sentence-transformers/all-MiniLM-L6-v2`.
- Generates semantic embeddings locally.
- Avoids the need for a paid embedding API.

## 6. Technologies Used

- Python
- LangChain
- RecursiveCharacterTextSplitter
- Hugging Face
- Sentence Transformers
- NumPy
- Cosine Similarity
- Git and GitHub

## 7. Key Learnings

- Understood why document chunking is important for AI applications.
- Learned how chunk size and overlap affect document splitting.
- Explored semantic embeddings using Hugging Face.
- Understood how cosine similarity compares text meaning.
- Learned to use local embedding models without depending on paid embedding APIs.
- Experimented with similarity scores across related and unrelated sentences.
- Prepared the foundation for semantic search and Retrieval-Augmented Generation (RAG).

## 8. Conclusion

Day 09 helped me understand how documents can be transformed into smaller text chunks and numerical representations using embeddings.

By implementing document splitting and local embeddings, I prepared StudyBuddy's knowledge base for the next stage of development: retrieving relevant information to answer user questions.

**Next Step:** Explore semantic search and connect the knowledge base with StudyBuddy.