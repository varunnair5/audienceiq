
# Check which Claude models are available to our API account.
# This only retrieves model information; it does not generate AI responses.

import anthropic
import getpass

# Securely enter the API key without displaying it.
api_key = getpass.getpass("Enter your Anthropic API key: ")

# Initialize the Anthropic client.
client = anthropic.Anthropic(api_key=api_key)

# Retrieve available models from Anthropic.
models = client.models.list(limit=100)

print("\nAvailable Claude models:\n")

for model in models.data:
    print(f"{model.display_name}: {model.id}")
