import llm
model = llm.get_model("groq/openai/gpt-oss-120b")
response = model.prompt("explain transformer in simple teerms.")
print(response.text())