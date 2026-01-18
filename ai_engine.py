import os
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
# export GROQ_API_KEY="gsk_XXXXXX"


llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.6
)

prompt_template_name = PromptTemplate(
    input_variables=["cuisine"],
    template="I want to open a restaurant for {cuisine} food. Suggest only one fancy restaurant name."
)

prompt_template_items = PromptTemplate(
    input_variables=["cuisine"],
    template="I want to open a restaurant for {cuisine} food. Suggest food items names, maximum five."
)

def generate_restaurant_name_and_items(cuisine):
    name_prompt = prompt_template_name.format(cuisine=cuisine)
    name_response = llm.invoke(name_prompt)

    items_prompt = prompt_template_items.format(cuisine=cuisine)
    items_response = llm.invoke(items_prompt)

    return {
        "restaurant_name": name_response.content,
        "menu_items": items_response.content
    }

if __name__ == "__main__":
    cuisine = input("Enter cuisine: ")
    result = generate_restaurant_name_and_items(cuisine)
    print(result)
