from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

llm = HuggingFacePipeline.from_model_id(
    model_id='TinyLlama/TinyLlama-1.1B-intermediate-step-1431k-3T',
    task='text-generation',
    pipeline_kwargs=dict(
        temperature = 0.1,
        max_new_tokens=100
    )
)

response = llm.invoke('what is the capital of India')

print(response)