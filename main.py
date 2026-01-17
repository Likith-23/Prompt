from google import genai
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt):
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents = prompt
        )
    return response.text

def silly_prompt():
    print("Welcome to the AI Prompt Engineering Tutorial")
    print("In this activitu we will learn about Clarity and Specificity and Contextual Information in crafting prompts for AI.")
    print("\nLets start by crafting a vague input, making it more specific, and then adding context")
    vague_prompt = input("\n Pleas enter a vague prompt (e.g. 'Tell me about technology')")
    
    print(f"\nYour Vague prompt: {vague_prompt}")
    vague_response = generate_response(vague_prompt)
    print("\n AI's response to the vague prompt:")
    print(vague_response)
    specific_prompt = input("\n Now Make the prompt more specific (e.g. Exaplain how AI works in self driving prompts)")
    
    print(f"\n Your Specific Prompt: {specific_prompt}")
    specific_respose = generate_response(specific_prompt)
    print("\n AI's Response to the specific prompt")
    print(specific_respose) 
    contextual_prompt = input("\nNow add context to your specific prompt (e.g Given the advancements in autonomous vehicle, explain how AI is used in self driving cars to make real-time driving decisions)")
    
    print(f"\n Your Contextual prompt: {contextual_prompt}")
    
    contextual_respose = generate_response(contextual_prompt)
    print("\n AI's Response to the contextual prompt") 
    
    print(contextual_respose) 
    print("\n---Reflection----")
    print("1. How did the AI's respose change when the prompt was made more specifc?") 
    print("How did the AI's reponse improve with the added context")
    print("3. Which prompt produced the relevant and tailored response? Why?")
silly_prompt()   
     