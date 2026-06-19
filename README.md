Persona Adaptive Customer Support Agent



Project Overview



This project is an AI-powered customer support chatbot that identifies customer personas, retrieves information from a support knowledge base, generates appropriate responses, and escalates sensitive issues to human support agents.



Supported Personas



Technical Expert

* Uses technical terminology
* Requests API, logs, configurations
* Prefers detailed explanations



Frustrated User



\* Uses emotional language

\* Reports repeated failures

\* Requires empathetic responses



Business Executive



\* Focuses on business impact

\* Prefers concise communication

\* Wants resolution timelines



\---



**Architecture**



User Query



↓



Persona Detection



↓



Knowledge Base Retrieval



↓



Response Generation



↓



Escalation Check



↓



Human Handoff Summary



\---



**Tech Stack**



\* Python

\* Streamlit

\* Google Gemini

\* Text-based Knowledge Base



\---



**Knowledge Base**



The chatbot uses support documents stored in the `data` folder:



\* password\_reset.txt

\* login\_issues.txt

\* billing\_policy.txt

\* api\_authentication.txt

\* account\_lockout.txt

\* email\_verification.txt

\* subscription\_cancel.txt

\* browser\_cache.txt

\* payment\_failure.txt

\* security\_policy.txt



\---



**Persona Detection Strategy**



A rule-based classification approach is used.



Technical keywords:



\* API

\* Authentication

\* Token

\* Server



Frustration keywords:



\* Refund

\* Complaint

\* Urgent

\* Nothing works



All other queries are treated as Business Executive queries.



\---



**Retrieval Strategy**



The chatbot searches support documents stored in the knowledge base and returns the most relevant document based on user query keywords.



\---



**Escalation Logic**



Conversations are escalated when:



\* Refund requests are detected

\* Billing issues are reported

\* Legal issues are mentioned

\* No relevant document is found



\---



**Example Queries**



1\. How do I reset my password?

2\. My API authentication is failing.

3\. I want a refund immediately.

4\. Login is not working.

5\. How does this issue affect business operations?



\---



**Future Improvements**



\* ChromaDB Integration

\* Vector Embeddings

\* Semantic Search

\* Multi-turn Conversation Memory

\* Advanced LLM-based Persona Detection



\---



**Setup Instructions**



1\. Install Python

2\. Install required libraries



pip install -r requirements.txt



3\. Run Streamlit



streamlit run app.py



\---



**Environment Variables**



Replace:



API\_KEY = "YOUR\_GEMINI\_API\_KEY"



with your own Gemini API key before running the application.



