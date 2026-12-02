# Multi-Capability AI Assistant

A Python assistant built with the Groq API that combines **3 core capabilities**, **4 function-calling tools**, **request routing**, **conversation memory**, and both **CLI** and **Gradio** interfaces.

## What It Does
- Routes incoming requests automatically to the appropriate capability, tool handler, or conversational chat.
- **Enhanced Email Writer:** Drafts structured emails with tone guidance and optional topic lookup via `web_search`.
- **Smart Summarizer:** Summarizes text in `short`, `medium`, or `detailed` lengths and reports word count and reduction analytics.
- **Chat Assistant (with Memory):** Preserves multi-turn conversation context for follow-up questions.
- **4 Tools:** Evaluates math expressions (`calculate`), performs topic lookups (`web_search`), computes list statistics (`analyze_data`), and converts currency/length units (`convert_units`).

## Capabilities & Tools

### Capabilities
1. **Enhanced Email Writer (`EnhancedEmailWriter`):** Generates emails with subject line, greeting, body, and closing, and can call `web_search` for background context.
2. **Smart Summarizer (`SmartSummarizer`):** Supports `[short]`, `[medium]`, and `[detailed]` styles and prints original/summary word counts plus percentage reduction.
3. **Chat Assistant (`ChatAssistant`):** Keeps message history across turns and removes failed user turns if an API error occurs.

### Tools
1. **`calculate`:** Evaluates basic arithmetic expressions safely (`+`, `-`, `*`, `/`, `%`, parentheses).
2. **`web_search`:** Returns sample notes for topics like `ai trends`, `technology`, and `email tips`, or a fallback note for other queries.
3. **`analyze_data`:** Computes `sum`, `average`, `max`, or `min` on a JSON list of numbers.
4. **`convert_units`:** Converts between supported currency (`USD`, `PKR`, `EUR`) and length (`m`, `km`, `mile`, `cm`) units.

## Installation
1. Clone or download this repository and open a terminal in the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
