# Technical Proposal – Contract Question Answering System

## 1. Problem

The company has contracts that are around 60 pages long. Employees may need to spend a lot of time reading the entire document to find answers to specific questions.

For example, they may need to know about payment terms, contract duration, termination conditions or penalties.

Reading the complete document every time is time-consuming. Therefore, I recommend building a simple system that allows employees to ask questions and get answers from the contract.

## 2. Recommended Approach

I recommend using a RAG (Retrieval-Augmented Generation) approach.

The system will work in the following way:

1. Upload the 60-page contract as a PDF.
2. Extract the text from the document.
3. Divide the text into smaller sections.
4. Convert each section into embeddings so that the system can understand the meaning of the text.
5. Store the embeddings in a vector database.
6. When an employee asks a question, the system searches for the most relevant sections.
7. An LLM uses those sections to prepare an answer.
8. The system displays the answer along with the relevant page number or section.

If the answer cannot be found in the contract, the system should clearly say that the information is not available.

## 3. Data Requirements

The following data is required:

- The original 60-page contract in PDF format.
- Extracted text from the contract.
- Important contract sections and page numbers.
- A list of sample questions and their correct answers for testing.

The contract should be stored securely because it may contain confidential company information.

## 4. Evaluation Metric and Target

I would use Answer Accuracy as the main evaluation metric.

I would prepare at least 30 sample questions from the contract and compare the system's answers with answers verified by a human reviewer.

**Target: At least 90% of the answers should be correct and supported by the relevant contract sections.**

I would also check whether the system provides correct page references and avoids making up answers.

## 5. Estimated Build Time

| Activity | Estimated Time |
|---|---|
| Collecting and understanding the contract | 1 day |
| Extracting and cleaning document text | 1 day |
| Creating embeddings and storing them | 2 days |
| Connecting the LLM and building the Q&A system | 2 days |
| Testing and making improvements | 2 days |
| **Total** | **8 working days** |

## 6. Key Trade-offs

**Advantages:**
- Saves time when searching large contracts.
- Employees can ask questions in simple language.
- Answers can include page references.
- Reduces the need to read the complete document repeatedly.

**Limitations:**
- The system may misunderstand some contract statements.
- Poor-quality PDF text can affect search results.
- LLM usage has an ongoing cost.
- Important legal information still needs human verification.

## 7. Final Recommendation

I recommend developing a small RAG-based prototype for contract question answering.

It can help employees find information quickly without reading all 60 pages. However, the system should only assist employees and should not replace legal professionals.

Important contract decisions must always be reviewed by a human.