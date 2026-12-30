import llm
model = llm.get_model("groq/openai/gpt-oss-120b")
response = model.prompt("explain artificial intelligence in simple words")
print(response.text())
