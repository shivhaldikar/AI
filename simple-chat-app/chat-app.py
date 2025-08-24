from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
from openai import AzureOpenAI
from dotenv import load_dotenv
import os

def main(): 

    # Clear the screen
    os.system('cls' if os.name == 'nt' else 'clear')

    try:
         # Get configuration settings 
        load_dotenv()

        model_deployment = os.getenv("MODEL_DEPLOYMENT")
        project_endpoint = os.getenv("PROJECT_ENDPOINT")

        if not project_endpoint:
            raise ValueError("PROJECT_ENDPOINT environment variable is not set.")
        
        if not model_deployment:
            raise ValueError("MODEL_DEPLOYMENT environment variable is not set.")

        project_client = AIProjectClient(
            credential=DefaultAzureCredential(
                exclude_evironment_credential=True,
                exclude_managed_identity_credential=True
            ),
            endpoint=project_endpoint,
        )

        # Get a chat client
        openai_client = project_client.get_openai_client(
            api_version="2024-10-21"                  # optional, defaults to latest
        )

        prompt = [
            {"role": "system", "content": "You are a helpful assistant that asnwers questions."}
        ]

      

        # Loop until the user types 'quit'
        while True:
            # Get input text
            input_text = input("Enter the prompt (or type 'quit' to exit): ")
            if input_text.lower() == "quit":
                break
            if len(input_text) == 0:
                print("Please enter a prompt.")
                continue
                    
            # Get a chat completion
            prompt.append({"role": "user", "content": input_text})
            response = openai_client.chat.completions.create(
                model=model_deployment,
                messages=prompt
            )

            completion = response.choices[0].message.content or ""
            print(completion)
            prompt.append({"role": "assistant", "content": completion})


    except Exception as ex:
                print(ex)

if __name__ == '__main__': 
    main()