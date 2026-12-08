# 3-Minute Presentation – Contract Q&A Proposal

Good morning everyone.

Today I am presenting my proposal for a Contract Question Answering System.

The company has contracts that are around 60 pages long. Employees may spend a lot of time searching for information such as payment terms, contract duration and termination conditions.

My idea is to build a system where employees can upload a contract and ask questions in normal language.

For this, I recommend using RAG, which means Retrieval-Augmented Generation.

First, the system extracts text from the PDF document and divides it into smaller sections. Then it converts those sections into embeddings and stores them in a vector database.

When an employee asks a question, the system searches for the most relevant sections and sends that information to an LLM. The LLM prepares an answer based on the retrieved information.

The answer will also include the relevant page number or section so that employees can verify it.

For the data, we need the original contract, extracted text, page numbers and some sample questions with correct answers.

For evaluation, I propose using at least 30 sample questions. My target is to achieve at least 90% answer accuracy, checked against answers verified by a human reviewer.

The estimated development time is around 8 working days.

The main advantages are saving time, making document searching easier and providing answers with references.

However, there are some limitations. The system may sometimes misunderstand contract language, and using an LLM has an additional cost. Therefore, important legal answers must be reviewed by a human.

**One possible question is: Why not just ask ChatGPT?**

ChatGPT can answer questions, but a normal conversation may not always be connected to the company's actual contract. It may also give answers without clear references to the correct pages.

With RAG, we connect the system to the actual contract, retrieve relevant information and ask the LLM to answer using that information. This makes the answers easier to verify.

My final recommendation is to build a small RAG prototype and test its accuracy before using it across the company.

Thank you.