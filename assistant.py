import json
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

MODEL_NAME = "openai/gpt-oss-120b"


def get_groq_client() -> Groq:
    """Initialize and return a Groq client using Colab Secrets or environment variables."""
    api_key = None

    try:
        from google.colab import userdata
        api_key = userdata.get("GROQ_API_KEY")
    except Exception:
        pass

    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. Add it to Google Colab Secrets or a .env file."
        )

    return Groq(api_key=api_key)


def web_search(query: str) -> str:
    """Mock search tool returning sample information for common topics or a general note."""
    if not query or not query.strip():
        return json.dumps({"error": "Search query cannot be empty."})

    results = {
        "ai trends": "Latest AI: Advanced reasoning, multimodal models, and agentic workflows.",
        "technology": "Tech news: Practical AI adoption across everyday tools is accelerating.",
        "email tips": "Email tips: Clear subject line, concise paragraphs, and a clear next step.",
    }

    query_lower = query.lower().strip()
    for keyword, info in results.items():
        if keyword in query_lower:
            return json.dumps({"query": query, "results": info})

    return json.dumps({"query": query, "results": f"General background notes on: {query}"})


def calculate(expression: str) -> str:
    """Safely evaluate a basic mathematical expression."""
    allowed_chars = set("0123456789+-*/().% ")
    if not expression or not isinstance(expression, str) or not set(expression).issubset(allowed_chars):
        return json.dumps({"error": "Invalid or unsupported math expression."})

    try:
        result = eval(expression, {"__builtins__": None}, {})
        return json.dumps({"expression": expression, "result": result})
    except ZeroDivisionError:
        return json.dumps({"error": "Cannot divide by zero."})
    except Exception as e:
        return json.dumps({"error": f"Calculation error: {e}"})


def analyze_data(data_string: str, operation: str) -> str:
    """Compute sum, average, max, or min on a JSON-encoded list of numbers."""
    try:
        data = json.loads(data_string)
        if not isinstance(data, list) or not data:
            return json.dumps({"error": "Provide a non-empty JSON list of numbers."})
        if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in data):
            return json.dumps({"error": "All items in the list must be numeric."})

        op = operation.lower().strip()
        if op == "sum":
            result = sum(data)
        elif op == "average":
            result = sum(data) / len(data)
        elif op == "max":
            result = max(data)
        elif op == "min":
            result = min(data)
        else:
            return json.dumps({"error": f"Unsupported operation: {operation}"})

        return json.dumps({"operation": op, "result": result})
    except Exception as e:
        return json.dumps({"error": f"Data analysis error: {e}"})


def convert_units(value: float, from_unit: str, to_unit: str) -> str:
    """Convert values across supported currency (USD, PKR, EUR) and length (m, km, mile, cm) units."""
    unit_aliases = {
        # Currency (static rates relative to 1 USD)
        "usd": ("currency", "usd"),
        "$": ("currency", "usd"),
        "dollar": ("currency", "usd"),
        "dollars": ("currency", "usd"),
        "pkr": ("currency", "pkr"),
        "rs": ("currency", "pkr"),
        "rupee": ("currency", "pkr"),
        "rupees": ("currency", "pkr"),
        "eur": ("currency", "eur"),
        "euro": ("currency", "eur"),
        "euros": ("currency", "eur"),
        # Length (base unit: meters)
        "m": ("length", "m"),
        "meter": ("length", "m"),
        "meters": ("length", "m"),
        "km": ("length", "km"),
        "kilometer": ("length", "km"),
        "kilometers": ("length", "km"),
        "mile": ("length", "mile"),
        "miles": ("length", "mile"),
        "cm": ("length", "cm"),
        "centimeter": ("length", "cm"),
        "centimeters": ("length", "cm"),
    }

    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return json.dumps({"error": "Value must be a valid number."})

    from_key = str(from_unit).strip().lower()
    to_key = str(to_unit).strip().lower()

    if from_key not in unit_aliases or to_key not in unit_aliases:
        return json.dumps({
            "error": f"Unsupported unit conversion from '{from_unit}' to '{to_unit}'."
        })

    from_cat, from_norm = unit_aliases[from_key]
    to_cat, to_norm = unit_aliases[to_key]

    if from_cat != to_cat:
        return json.dumps({
            "error": f"Cannot convert between {from_cat} ({from_norm}) and {to_cat} ({to_norm})."
        })

    if from_norm == to_norm:
        return json.dumps({
            "original_value": value,
            "from_unit": from_norm,
            "to_unit": to_norm,
            "converted_value": round(float(value), 4),
        })

    if from_cat == "currency":
        to_usd = {"usd": 1.0, "pkr": 278.0, "eur": 0.92}
        usd_amount = float(value) / to_usd[from_norm]
        converted = usd_amount * to_usd[to_norm]
    else:
        to_meters = {"m": 1.0, "km": 1000.0, "mile": 1609.344, "cm": 0.01}
        meters_val = float(value) * to_meters[from_norm]
        converted = meters_val / to_meters[to_norm]

    return json.dumps({
        "original_value": value,
        "from_unit": from_norm,
        "to_unit": to_norm,
        "converted_value": round(converted, 4),
        "note": "Static/mock conversion rates used for demonstration.",
    })


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate a mathematical expression such as '0.15 * 240' or '(50 + 25) * 2'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "Math expression to evaluate"}
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "Search for background information or trends on a topic.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"}
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_data",
            "description": "Calculate sum, average, max, or min on a JSON array of numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "data_string": {
                        "type": "string",
                        "description": "JSON string of numbers, e.g. '[10, 20, 30]'",
                    },
                    "operation": {
                        "type": "string",
                        "enum": ["sum", "average", "max", "min"],
                        "description": "Statistical operation to run",
                    },
                },
                "required": ["data_string", "operation"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "convert_units",
            "description": "Convert a numeric value between supported currency (USD, PKR, EUR) or length (m, km, mile, cm) units.",
            "parameters": {
                "type": "object",
                "properties": {
                    "value": {"type": "number", "description": "Numeric value to convert"},
                    "from_unit": {"type": "string", "description": "Source unit (e.g., USD, PKR, km, miles)"},
                    "to_unit": {"type": "string", "description": "Target unit (e.g., PKR, USD, miles, km)"},
                },
                "required": ["value", "from_unit", "to_unit"],
            },
        },
    },
]

TOOL_FUNCTIONS = {
    "calculate": calculate,
    "web_search": web_search,
    "analyze_data": analyze_data,
    "convert_units": convert_units,
}


class EnhancedEmailWriter:
    """Writes emails in a chosen tone and optionally researches topics first."""

    def __init__(self, client: Groq, model_name: str = MODEL_NAME):
        self.client = client
        self.model_name = model_name
        self.tools = [TOOLS[1]]  # web_search schema

    def write(self, description: str, tone: str = "professional") -> str:
        if not description or not description.strip():
            return "Please provide a description of the email you want to write."

        system_prompt = (
            f"You are a helpful email writer. Write in a {tone} tone. "
            "Use web_search if researching the topic would improve the email. "
            "Always include a clear Subject line, greeting, body, and closing."
        )

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Write an email for: {description.strip()}"},
        ]

        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                tools=self.tools,
            )
            msg = response.choices[0].message

            if msg.tool_calls:
                messages.append(msg)
                for tool_call in msg.tool_calls:
                    args = json.loads(tool_call.function.arguments or "{}")
                    search_output = web_search(args.get("query", description))
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": search_output,
                    })

                final_resp = self.client.chat.completions.create(
                    model=self.model_name,
                    messages=messages,
                )
                return final_resp.choices[0].message.content

            return msg.content
        except Exception as e:
            return f"Error generating email: {e}"


class SmartSummarizer:
    """Summarizes text in different lengths and reports word count analytics."""

    STYLES = {
        "short": "1-2 concise sentences",
        "medium": "a short paragraph of 2-3 sentences",
        "detailed": "a clear, thorough summary with key takeaways",
    }

    def __init__(self, client: Groq, model_name: str = MODEL_NAME):
        self.client = client
        self.model_name = model_name

    def summarize(self, text: str, style: str = "medium") -> str:
        if not text or not text.strip():
            return "Please provide some text to summarize."

        chosen_style = style.lower().strip()
        instruction = self.STYLES.get(chosen_style, self.STYLES["medium"])

        cleaned_text = text.strip()
        original_words = len(cleaned_text.split())
        sentence_est = cleaned_text.count(".") + cleaned_text.count("!") + cleaned_text.count("?")

        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {
                        "role": "system",
                        "content": f"You are a concise summarizer. Summarize in {instruction}.",
                    },
                    {"role": "user", "content": cleaned_text},
                ],
                temperature=0.3,
            )
            summary = response.choices[0].message.content.strip()
            summary_words = len(summary.split())
            reduction_pct = ((original_words - summary_words) / original_words) * 100

            return (
                f"Summary Analytics\n"
                f"- Original: {original_words} words (~{sentence_est} sentences)\n"
                f"- Summary: {summary_words} words\n"
                f"- Reduction: {reduction_pct:.1f}%\n"
                f"- Style: {chosen_style}\n\n"
                f"Summary:\n{summary}"
            )
        except Exception as e:
            return f"Error summarizing text: {e}"


class ChatAssistant:
    """Maintains conversation history across turns."""

    def __init__(
        self,
        client: Groq,
        model_name: str = MODEL_NAME,
        system_prompt: str = "You are a helpful, clear AI assistant.",
    ):
        self.client = client
        self.model_name = model_name
        self.history = [{"role": "system", "content": system_prompt}]

    def chat(self, user_message: str) -> str:
        if not user_message or not user_message.strip():
            return "Please enter a message."

        self.history.append({"role": "user", "content": user_message.strip()})

        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=self.history,
            )
            reply = response.choices[0].message.content
            self.history.append({"role": "assistant", "content": reply})
            return reply
        except Exception as e:
            self.history.pop()
            return f"Error during chat: {e}"


class MultiCapabilityAssistant:
    """Routes user requests to 3 capabilities or 4 tools while keeping chat memory."""

    HELP_TEXT = """
Multi-Capability Assistant - Commands & Examples
----------------------------------------------
- Email Writer:   "Write a friendly email to the team about Friday's sprint demo"
- Summarizer:     "Summarize: <paste your text here>" (optional tags: [short], [medium], [detailed])
- Tools:          "Calculate 15% of 240", "Convert 100 USD to PKR", "Analyze [10, 20, 30] average", "Search AI trends"
- Chat (Memory):  Any general question or follow-up (remembers earlier turns)
- Commands:       Type 'help' to see this menu, or 'exit' / 'quit' to stop
"""

    def __init__(self, client: Groq, model_name: str = MODEL_NAME, tools=None, tool_functions=None):
        self.client = client
        self.model_name = model_name
        self.tools = tools if tools is not None else TOOLS
        self.tool_functions = tool_functions if tool_functions is not None else TOOL_FUNCTIONS

        self.email_writer = EnhancedEmailWriter(client, model_name)
        self.summarizer = SmartSummarizer(client, model_name)
        self.chat_assistant = ChatAssistant(client, model_name)

    def route_request(self, request: str) -> str:
        """Route a user request to a capability or tool handler."""
        text = request.lower().strip()

        if text in {"help", "?"}:
            return "help"
        if text in {"exit", "quit"}:
            return "exit"

        email_triggers = ("email", "write to", "compose", "draft a mail", "send a message to")
        if any(phrase in text for phrase in email_triggers):
            return "email"

        summary_triggers = ("summarize", "summary", "tl;dr", "tldr")
        if any(word in text for word in summary_triggers):
            return "summarize"

        tool_triggers = (
            "calculate", "math", "convert", "from ", " to pkr", " to usd", " to eur",
            " to km", " to miles", " to meters", " to cm",
            "average", "mean", "sum", "max", "min", "analyze",
            "search", "look up", "find info",
        )
        if any(word in text for word in tool_triggers):
            return "tools"

        return "chat"

    def _extract_summary_input(self, request: str) -> tuple[str, str]:
        """Extract optional style tag and text after a summary prefix while preserving case."""
        style = "medium"
        cleaned = request.strip()

        lower = cleaned.lower()
        for prefix in ("summarize:", "summarize", "summary:", "summary"):
            if lower.startswith(prefix):
                cleaned = cleaned[len(prefix):].strip(" :-")
                break

        for candidate_style in ("short", "medium", "detailed"):
            tag = f"[{candidate_style}]"
            idx = cleaned.lower().find(tag)
            if idx != -1:
                style = candidate_style
                cleaned = (cleaned[:idx] + cleaned[idx + len(tag):]).strip()
                break

        return cleaned, style

    def run_tools(self, query: str) -> str:
        """Execute a tool-calling loop and return the final model response."""
        messages = [
            {
                "role": "system",
                "content": (
                    "You are a precise assistant with tools for math (calculate), "
                    "search (web_search), numeric lists (analyze_data), and unit/currency "
                    "conversion (convert_units). Always call the appropriate tool when needed."
                ),
            },
            {"role": "user", "content": query.strip()},
        ]

        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
                tools=self.tools,
            )
            msg = response.choices[0].message

            if not msg.tool_calls:
                return msg.content

            messages.append(msg)

            for tool_call in msg.tool_calls:
                fn_name = tool_call.function.name
                raw_args = tool_call.function.arguments or "{}"

                try:
                    fn_args = json.loads(raw_args)
                except json.JSONDecodeError:
                    fn_args = {}

                print(f"Calling tool: {fn_name} with {fn_args}")

                tool_fn = self.tool_functions.get(fn_name)
                if not tool_fn:
                    tool_result = json.dumps({"error": f"Unknown tool: {fn_name}"})
                else:
                    try:
                        tool_result = tool_fn(**fn_args)
                    except TypeError as e:
                        tool_result = json.dumps({"error": f"Invalid arguments for {fn_name}: {e}"})
                    except Exception as e:
                        tool_result = json.dumps({"error": f"Tool execution failed: {e}"})

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": str(tool_result),
                })

            final_response = self.client.chat.completions.create(
                model=self.model_name,
                messages=messages,
            )
            return final_response.choices[0].message.content

        except Exception as e:
            return f"Error running tools: {e}"

    def process(self, request: str) -> str:
        """Validate input, route the request, and return the result."""
        if not isinstance(request, str) or not request.strip():
            return "Please enter a valid request (type 'help' for examples)."

        route = self.route_request(request)

        if route == "help":
            return self.HELP_TEXT.strip()
        if route == "exit":
            return "EXIT"
        if route == "email":
            return self.email_writer.write(request)
        if route == "summarize":
            text_to_summarize, style = self._extract_summary_input(request)
            if not text_to_summarize:
                return "Please provide text to summarize after 'Summarize:'."
            return self.summarizer.summarize(text_to_summarize, style=style)
        if route == "tools":
            return self.run_tools(request)

        return self.chat_assistant.chat(request)

    def start_cli(self):
        """Interactive loop for running the assistant in terminal or Colab."""
        print("Multi-Capability Assistant ready! Type 'help' for commands or 'exit' to quit.\n")
        while True:
            try:
                user_input = input("You: ")
            except (KeyboardInterrupt, EOFError):
                print("\nSession ended.")
                break

            if not user_input.strip():
                print("Please enter something! (Type 'help' or 'exit')\n")
                continue

            output = self.process(user_input)
            if output == "EXIT":
                print("Goodbye!")
                break

            print(f"\nAssistant:\n{output}\n" + "-" * 60)


if __name__ == "__main__":
    client = get_groq_client()
    assistant = MultiCapabilityAssistant(client, MODEL_NAME)
    assistant.start_cli()
