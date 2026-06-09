from dotenv import dotenv_values
from openai import OpenAI


class Chatbot:
    """
    A reusable chatbot template using OpenAI Responses API.
    You can create multiple bots with different personalities.
    """

    def __init__(self, system_prompt):
        """
        This runs when you create a new chatbot instance.
        It sets up API access and initial memory.
        """

        # Load API key
        env_vars = dotenv_values('.env')

        # Create OpenAI client
        self.client = OpenAI(api_key=env_vars['OPENAI_API_KEY'])

        # Store conversation history
        self.messages = []

        # Set system prompt (personality)
        self.messages.append({
            "role": "system",
            "content": system_prompt
        })


    def _format_messages(self):
        """
        INTERNAL METHOD (helper function)
        Converts messages into the format required by the Responses API.
        """

        formatted = []

        for msg in self.messages:
            formatted.append({
                "role": msg["role"],
                "content": [
                    {
                        "type": "input_text",
                        "text": msg["content"]
                    }
                ]
            })

        return formatted


    def send(self, user_input):
        """
        Sends a message to the chatbot and returns the reply.
        """

        # Add user input to memory
        self.messages.append({
            "role": "user",
            "content": user_input
        })

        # Format messages for API
        formatted_messages = self._format_messages()

        # Call OpenAI API
        response = self.client.responses.create(
            model="gpt-5.4-mini",
            input=formatted_messages
        )

        # Extract reply
        reply = response.output_text

        # Save assistant reply to memory
        self.messages.append({
            "role": "assistant",
            "content": reply
        })

        return reply


    def chat(self):
        """
        Runs an interactive chat loop in the terminal.
        Now safely handles Ctrl+C (KeyboardInterrupt).
        """

        print("\nChatbot is ready! (type quit() to exit)\n")

        try:
            while True:
                user_input = input("You: ")

                if user_input == "quit()":
                    print("Goodbye!")
                    break

                reply = self.send(user_input)

                print("\nAssistant:", reply, "\n")

        except KeyboardInterrupt:
            print("\n\nChatbot stopped manually. Goodbye!")


    def reset(self):
        """
        Clears conversation history but keeps system prompt.
        """

        system_message = self.messages[0]

        self.messages = [system_message]