from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
import os

llm= HuggingFacePipeline.from_model_id(
    model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = " text-generation",
    pipeline_kwargs=dict(
        temperature=0.5,
        max_new_tokens=100
    )
    
)
model = ChatHuggingFace(llm= llm)
result = model.invoke("What is the capital of Nepal")
print(result.content)


# from langchain_huggingface import HuggingFacePipeline
# from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

# model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"  # replace with your model name

# tokenizer = AutoTokenizer.from_pretrained(model_id)
# model = AutoModelForCausalLM.from_pretrained(model_id)

# pipe = pipeline(
#     "text-generation",
#     model=model,
#     tokenizer=tokenizer,
#     max_length=512,
#     temperature=0.7,
#     do_sample=True
# )

# llm = HuggingFacePipeline(pipeline=pipe)

# response = llm.invoke("What is computer science?")
# print(response)


