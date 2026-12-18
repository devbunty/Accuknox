1) Can code under supervision across LLM, Deep Learning, AI, and ML. I have a basic understanding of the concepts and can implement, modify, and debug code with guidance, but need supervision for complex projects.


2) An LLM-based chatbot consists of these key components:**

* Frontend: User-friendly chat interface with real-time responses.
* API Layer: Handles requests, authentication, and session management
* Input Guardrails: Detects harmful inputs, prompt injections, and sensitive data.
* Conversation Memory: Maintains chat history and context.
* RAG: Retrieves relevant information from external documents using embeddings and vector databases.
* Prompt Builder: Combines instructions, context, and user queries
* LLM: Generates intelligent, context-aware responses.
* Tool Calling: Connects the chatbot to external APIs and databases.
* Output Guardrails: Checks responses for accuracy, safety, and data leakage.
* Monitoring \& Evaluation: Tracks performance, response quality, latency, and cost.             



3)   Vector databases



A vector database stores embeddings, which are numeric vectors produced by a model so that texts (or images) with similar meaning end up close together. Instead of matching keywords, it finds the nearest neighbors of a query vector using a measure like cosine similarity. Checking every vector is too slow at scale, so these databases use approximate nearest neighbor indexes such as HNSW or IVF to trade a little accuracy for large speed gains. They also store metadata (source, date, tenant, permissions) so searches can be filtered, and many support hybrid search that combines vector and keyword scoring. They are the retrieval layer behind RAG, semantic search and recommendations.



Hypothetical problem: an internal security-policy assistant for a mid-sized company. Employees ask questions over about 200,000 chunks from ISO 27001 policies, audit reports and procedures. The company already runs PostgreSQL, and access must respect each user's permissions, with strong filtering on department and document sensitivity.


My choice: PostgreSQL with pgvector.(i previously worked on PostgreSQL)

At this scale (hundreds of thousands to a few million vectors), pgvector's HNSW index gives good speed and recall.
Documents, metadata, permissions and embeddings sit in one system, so permission filters are ordinary SQL joins. That is simpler and safer than syncing two databases.
There is no new infrastructure, no extra vendor in a compliance review, and data stays in the company's own environment.
Backups, access control and audit logging come from tooling the team already knows.



