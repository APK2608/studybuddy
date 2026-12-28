# Day 08 – Document Loading and Summarisation with LangChain

## Objective

Learn how to load documents from different sources and summarise their content using LangChain. Understand the difference between Stuff and Map-Reduce summarisation techniques and integrate document summarisation into the StudyBuddy application.

## 1. Key Concepts Learned

### LangChain Document

LangChain represents loaded content using the `Document` object. It contains two important fields:

- `page_content`: The actual text extracted from the document.
- `metadata`: Additional information about the document, such as its source, page number and other details.

### Document Loaders

Document loaders help retrieve content from different file formats and sources.

| Loader | Purpose |
|---|---|
| `PyPDFLoader` | Loads content from PDF files |
| `WebBaseLoader` | Loads content from web pages |
| `TextLoader` | Loads content from TXT files |
| `CSVLoader` | Loads content from CSV files |

### Context Window and Token Cost

A context window is the maximum amount of text a language model can process in a single interaction.

Sending large documents can increase token usage and may exceed the model's context or rate limits. Splitting documents into smaller chunks helps manage large inputs.

## 2. Summarisation Techniques

### Stuff Summarisation

Stuff summarisation combines the document content and sends it to the language model in a single prompt.

**Workflow:**

1. Load the document.
2. Extract its text.
3. Pass the complete text into one prompt.
4. Generate the summary.

**Advantages:**
- Simple to implement.
- Faster for short documents.
- Allows the model to consider the complete input together.

**Limitations:**
- Not suitable for very large documents.
- Can exceed the model's context window or token limits.

### Map-Reduce Summarisation

Map-Reduce is useful when working with large documents.

**Workflow:**

1. Load the document.
2. Split the content into smaller chunks.
3. Generate an individual summary for each chunk (Map).
4. Combine the chunk summaries.
5. Generate a final summary from the combined summaries (Reduce).

**Advantages:**
- Handles larger documents.
- Processes content in manageable chunks.
- Reduces the amount of text sent to the final summarisation step.

**Limitations:**
- Requires multiple model calls.
- Can take longer than Stuff summarisation.
- Some details may be lost when combining summaries.

## 3. Practical Challenge

The following document sources were used to practise LangChain document loading:

- PDF document using `PyPDFLoader`.
- Web page using `WebBaseLoader`.
- Text file using `TextLoader`.

The practice script printed the number of loaded documents and their metadata to understand how LangChain represents different sources.

### Summarisation Experiments

**Experiment 1: Stuff Summarisation**

Used Stuff summarisation to summarise the content of a web page by passing its extracted text directly into the summarisation prompt.

**Experiment 2: Map-Reduce Summarisation**

Used Map-Reduce to summarise a PDF document by splitting its content into smaller sections, summarising each section and combining the results into a final summary.

### Stuff vs Map-Reduce Comparison

| Comparison | Stuff | Map-Reduce |
|---|---|---|
| Input | Complete text | Smaller text chunks |
| Model calls | Usually one | Multiple |
| Speed | Faster for short documents | Usually slower |
| Large documents | Less suitable | More suitable |
| Implementation | Simple | More complex |
| Information handling | Considers the input together | Combines summaries, so some details may be lost |

**Conclusion:** Stuff is a good choice for short documents because it is simple and fast. Map-Reduce is more suitable for larger documents because it processes content in smaller chunks.

## 4. StudyBuddy Project Implementation

Extended the existing StudyBuddy application with a document-loading and summarisation feature.

### New File: `studybuddy/loaders.py`

Created a `load_all(folder)` function to:

- Find PDF and TXT files inside the `data/` folder.
- Load PDF documents using `PyPDFLoader`.
- Load text documents using `TextLoader`.
- Return the loaded LangChain Document objects with their metadata.

### Updated File: `studybuddy/chains.py`

Added a summarisation chain using LangChain prompt templates and the existing language model.

Implemented Map-Reduce summarisation to split long document content into chunks, summarise the chunks and generate a final summary.

### Updated File: `app.py`

Added a new **Summarise Notes** mode to the Streamlit application.

Features:
- Automatically detects PDF and TXT files in the `data/` folder.
- Displays the available documents.
- Shows the number of loaded document pages and files.
- Generates a combined summary using the summarisation chain.
- Displays the generated summary.
- Provides an option to download the summary as a text file.

Existing Chat, Explain and Flashcards modes were retained.

## 5. Key Learnings

- Understood how LangChain Document objects store content and metadata.
- Learned to load PDF, web and text documents using different loaders.
- Understood the difference between Stuff and Map-Reduce summarisation.
- Learned why document chunking is useful for handling large inputs.
- Integrated document loading and AI-powered summarisation into a Streamlit application.
- Understood how token limits and API rate limits affect document summarisation.

## 6. Conclusion

Day 08 helped me understand how to work with external documents using LangChain and build practical summarisation workflows.

I extended StudyBuddy into a more useful learning assistant by adding document loading and AI-powered note summarisation.

**Next Step:** Continue exploring AI agent workflows and improve StudyBuddy with more intelligent learning features.