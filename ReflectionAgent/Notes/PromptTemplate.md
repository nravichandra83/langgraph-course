# What are ChatPromptTemplate and MessagePlaceHolder in langchain? what are they used for? illustrate with example

Let’s demystify these two—**ChatPromptTemplate** and **MessagesPlaceholder**—because once they click, LangChain feels *way* less magical and much more controllable 🙂

---

## 1️⃣ ChatPromptTemplate

**What it is**

`ChatPromptTemplate` is LangChain’s way of **building structured chat prompts** for chat-based LLMs (GPT-4, GPT-4o, etc.).

Instead of writing one giant string prompt, you define:

* **who says what** (system / human / ai)
* **where variables go**
* **how messages are combined**

Think of it as a **blueprint for a conversation**.

---

### Why not just use a string?

Because chat models don’t think in plain text—they think in **messages with roles**.

This 👇 is better than a single string:

```text
System: You are a helpful assistant
Human: Explain LangChain
```

---

### Basic Example

```python
from langchain.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "Explain {topic} in simple terms.")
])

messages = prompt.format_messages(topic="LangChain")
```

**What happens**

* `{topic}` is replaced at runtime
* You get a **list of chat messages**, not a string
* That list is sent directly to the chat model

---

### Output looks like (conceptually)

```python
[
  SystemMessage(content="You are a helpful assistant."),
  HumanMessage(content="Explain LangChain in simple terms.")
]
```

---

### When should you use ChatPromptTemplate?

✅ When using **chat models**
✅ When prompts have **variables**
✅ When you want **clear role separation**
✅ When building **chains, agents, or RAG**

---

## 2️⃣ MessagesPlaceholder

**What it is**

`MessagesPlaceholder` is a **slot for messages that are not known in advance**.

Most commonly used for:

* conversation history
* memory
* tool/agent scratchpads

It literally means:

> “I don’t know what messages will be here yet, but I’ll insert them later.”

---

### Why is this needed?

Imagine a chatbot. You *cannot* hardcode past messages.

Instead of rebuilding the prompt every turn, you do this:

```python
MessagesPlaceholder("chat_history")
```

LangChain fills it dynamically.

---

## 3️⃣ ChatPromptTemplate + MessagesPlaceholder (Together)

This is the **real power combo** 🔥

---

### Example: Chatbot with Memory

```python
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    MessagesPlaceholder("chat_history"),
    ("human", "{question}")
])
```

At runtime:

```python
prompt.format_messages(
    chat_history=[
        ("human", "What is LangChain?"),
        ("ai", "LangChain is a framework for LLM apps.")
    ],
    question="Explain ChatPromptTemplate"
)
```

---

### What gets sent to the LLM

```text
System: You are a helpful assistant
Human: What is LangChain?
AI: LangChain is a framework for LLM apps.
Human: Explain ChatPromptTemplate
```

💡 No manual concatenation
💡 No fragile string hacks
💡 Clean conversational flow

---

## 4️⃣ Typical Use Cases

### 🧠 Conversation Memory

```python
MessagesPlaceholder("history")
```

### 🤖 Agents (scratchpad)

```python
MessagesPlaceholder("agent_scratchpad")
```

### 📚 RAG (retrieved documents as messages)

```python
MessagesPlaceholder("context")
```

---

## 5️⃣ Mental Model (Easy Way to Remember)

| Component           | Think of it as                      |
| ------------------- | ----------------------------------- |
| ChatPromptTemplate  | Prompt **structure / skeleton**     |
| MessagesPlaceholder | **Dynamic hole** in that structure  |
| format_messages()   | Filling the skeleton with real data |

---

## 6️⃣ Common Mistake ⚠️

❌ Forgetting to pass the placeholder variable:

```python
prompt.format_messages(question="Hi")
```

✅ Correct:

```python
prompt.format_messages(
    question="Hi",
    chat_history=[]
)
```

Even if empty, placeholders **must be supplied**.

---

## TL;DR

* **ChatPromptTemplate** → defines *how* messages are structured
* **MessagesPlaceholder** → injects *dynamic message lists*
* Together → enable clean chat history, memory, agents, and RAG pipelines

