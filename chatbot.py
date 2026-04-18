import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file
load_dotenv()

def main():
    # 1. Initialize Gemini LLM
    # Make sure GOOGLE_API_KEY is set in your .env file
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found. Please set it in a .env file.")
        return

    # Using the latest available model from 2026
    model_name = "gemini-2.5-flash"
    print(f"Initializing with model: {model_name}")

    llm = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=0.7
    )

    # 2. Initialize Prompt Template with Dynamic Conversation History
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="You are an intelligent chatbot. Answer the following question and be helpful."),
        MessagesPlaceholder(variable_name="history"),
        MessagesPlaceholder(variable_name="question")
    ])

    # 3. Initialize Output Parser
    parser = StrOutputParser()

    # 4. Chain the prompt, LLM, and output parser
    chain = prompt | llm | parser

    # 5. Interactive Chat Session
    print("\n--- Simple LangChain Chatbot ---")
    print("Type 'exit' or 'quit' to stop the chat.")
    
    history = []
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
                
            if user_input.lower() in ['exit', 'quit']:
                break
                
            # Invoke the chain
            response = chain.invoke({
                "history": history,
                "question": [HumanMessage(content=user_input)]
            })
            
            print(f"Bot: {response}")
            
            # Update history
            history.append(HumanMessage(content=user_input))
            history.append(AIMessage(content=response))
            
        except KeyboardInterrupt:
            print("\nExiting chat...")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
