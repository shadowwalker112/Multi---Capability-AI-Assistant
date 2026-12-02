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

---

### 5. `examples.txt`

```text
=== Example 1: Help Command ===
Input: help
Output:
Multi-Capability Assistant - Commands & Examples
----------------------------------------------
- Email Writer:   "Write a friendly email to the team about Friday's sprint demo"
- Summarizer:     "Summarize: <paste your text here>" (optional tags: [short], [medium], [detailed])
- Tools:          "Calculate 15% of 240", "Convert 100 USD to PKR", "Analyze [10, 20, 30] average", "Search AI trends"
- Chat (Memory):  Any general question or follow-up (remembers earlier turns)
- Commands:       Type 'help' to see this menu, or 'exit' / 'quit' to stop

=== Example 2: Unit Converter Tool ===
Input: Convert 100 USD to PKR
Tool Called: convert_units(value=100, from_unit="USD", to_unit="PKR")
Output: 100 USD is equal to 27,800 PKR (based on the static conversion rate of 1 USD = 278 PKR).

=== Example 3: Calculator Tool ===
Input: Calculate 15% of 240
Tool Called: calculate(expression="0.15 * 240")
Output: 15% of 240 is 36.0.

=== Example 4: Data Analyzer Tool ===
Input: Analyze [12, 18, 24, 30] average
Tool Called: analyze_data(data_string="[12, 18, 24, 30]", operation="average")
Output: The average of [12, 18, 24, 30] is 21.0.

=== Example 5: Smart Summarizer ===
Input: Summarize: [short] Agentic AI systems combine language models with external tools and persistent memory to handle multi-step workflows reliably.
Output:
Summary Analytics
- Original: 17 words (~1 sentences)
- Summary: 12 words
- Reduction: 29.4%
- Style: short

Summary:
Agentic AI systems pair language models with tools and memory for multi-step tasks.

=== Example 6: Enhanced Email Writer ===
Input: Write a friendly email to the team about Friday's sprint demo
Output:
Subject: Quick Heads-Up: Friday's Sprint Demo!

Hi Team,

Just a quick note to remind everyone about our sprint demo this Friday...
