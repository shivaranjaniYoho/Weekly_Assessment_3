# Solution Decision Framework – 5 Business Problems

## 1. Decision Table

| Business Problem | Input Type | Output Type | Constraints (Latency, Cost, Explainability) | Recommended Tool | Human Review / AI Should NOT Be Used |
|---|---|---|---|---|---|
| GST calculation on invoices | Invoice amount, GST rate, product details | GST amount and final invoice total | Must be fast, accurate and low cost. Calculations should be easy to verify. | Rule-based system using Python or SQL | No human review needed for normal calculations, but exceptions should be checked. AI should NOT be used because GST calculation follows fixed rules and formulas. |
| Current leave balance of an employee | Employee ID, leave records, approved leave and available leave days | Remaining leave balance | Must provide accurate and updated results quickly. Employee information must remain private. | SQL database with a simple application or API | Human review is needed for unusual leave corrections or disputes. AI should NOT be used because this is a straightforward database calculation. |
| Ranking resumes for a role | Resumes, job description, skills, qualifications and experience | Ranked list of suitable candidates | Should process resumes quickly, keep costs reasonable and explain why candidates match the role. | NLP-based resume matching system with keyword and skill matching | HR must review every shortlist and make the final hiring decision. AI should NOT make automatic rejection or final hiring decisions. |
| Answering questions from a 60-page contract | Contract document in PDF format and user questions | Answers with relevant contract sections and page references | Answers should be accurate, reasonably fast, affordable and easy to verify. | RAG (Retrieval-Augmented Generation) using embeddings and an LLM | A legal or contract expert must review important answers before taking action. AI should NOT make final legal decisions. |
| Forecasting next month's sales | Previous sales records, dates, products, prices and seasonal information | Predicted sales for the next month | Should provide useful predictions at a reasonable cost. Results should be explainable and updated regularly. | Machine Learning regression or time-series forecasting model | Sales managers should review predictions before making business decisions. AI should NOT be the only basis for major financial decisions. |

## 2. Short Decision Notes

1. **GST Calculation:** A normal formula-based program is better than AI because the calculation follows fixed GST rules. It is simpler, cheaper and more reliable.

2. **Leave Balance:** A database query is enough to find an employee's available leave. There is no need to use machine learning or an LLM.

3. **Resume Ranking:** A matching system can help HR save time by finding resumes that match the job requirements. However, the final selection should always be made by a human.

4. **Contract Q&A:** A RAG-based system is suitable because it can search the contract and provide answers based on the actual document. It can also show the relevant page or section for verification.

5. **Sales Forecasting:** Machine learning can identify patterns in previous sales data and estimate future sales. However, the predictions should be checked against actual business conditions.

## 3. Overall Recommendation

AI is not necessary for every business problem. Simple calculations and database queries can solve some problems more accurately and at a lower cost.

Machine learning is useful for finding patterns and making predictions. An LLM-based solution is useful when employees need to ask questions about large documents.

Human review is especially important for hiring decisions, legal information and important business decisions.