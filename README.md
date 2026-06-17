# Python → C# Translator

A simple command-line tool that uses OpenAI's GPT-4o model to translate Python code into C#. Paste your Python code into the terminal, and the script sends it to the OpenAI API and prints back the equivalent C# code.

## How It Works

1. The script prompts you to paste your Python code into the terminal.
2. You type your code, then type `END` on its own line to signal you're finished.
3. The collected code is sent to OpenAI's `gpt-4o-2024-08-06` model with a prompt asking for a clean C# translation.
4. The translated C# code is printed to the console.

## Requirements

- Python 3.8 or higher
- An OpenAI API key
- The following Python packages:
  - `openai`
  - `python-dotenv`

## Setup

1. **Clone or download this project.**

2. **Install dependencies:**

   ```bash
   pip install openai python-dotenv
   ```

3. **Create a `.env` file** in the same directory as the script, and add your OpenAI API key:

   ```
   OPENAI_API_KEY=your-api-key-here
   ```

   > **Note:** Make sure `.env` is included in your `.gitignore` so your API key never gets committed to version control.

## Usage

Run the script from the terminal:

```bash
python translator.py
```

When prompted, paste your Python code. Once you're done, type `END` on a new line and press Enter:

```
Welcome to the Python -> C# translator!
please paste your python code and on a SEPERATE line type END when you are done
def add(a, b):
    return a + b
END
```

The script will then print the translated C# code:

```
===== C# code =====

public static int Add(int a, int b)
{
    return a + b;
}
```

## Configuration

You can adjust the following variables near the top of the script:

| Variable      | Description                                                |
|---------------|--------------------------------------------------------------|
| `model`       | The OpenAI model used for translation (default: `gpt-4o-2024-08-06`) |
| `max_tokens`  | Maximum length of the generated response (default: `800`)   |
| `temperature` | Controls randomness of output; lower = more deterministic (default: `0.1`) |

## Limitations

- Long or complex Python scripts may be truncated if they exceed the `max_tokens` limit.
- The translation quality depends on the model and may require manual review, especially for code using Python-specific libraries or idioms that don't map cleanly to C#.
- This script does not validate or compile the generated C# code; you should test it before using it in production.

## License

This project is provided as-is for personal or educational use.
