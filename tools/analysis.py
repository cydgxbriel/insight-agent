from langchain_openai import ChatOpenAI

def analyze_text(texts: list[str], instruction: str) -> str:
    llm = ChatOpenAI(model="gpt-4o", temperature=0)
    combined = "\n\n---\n\n".join(f"**Text {i+1}:**\n{t}" for i, t in enumerate(texts))
    prompt = f"Instruction: {instruction}\n\nTexts:\n{combined}\n\nProvide a structured analysis in markdown format."
    result = llm.invoke(prompt)
    return result.content
