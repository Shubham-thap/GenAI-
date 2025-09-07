from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence, RunnableParallel

load_dotenv()
prompt1 = PromptTemplate(
    template='Gnerate a tweet about {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='Gnerate a limkedin post about {topic}',
    input_variables=['topic']
)
llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    task="text-generation"
)
model = ChatHuggingFace(llm = llm)
parser= StrOutputParser()

parallel_chain= RunnableParallel({
    'tweet':RunnableSequence(prompt1,model,parser),
    'LinkedIn':RunnableSequence(prompt2,model,parser)
})
result= parallel_chain.invoke({'topic':'AI'})
print(result['tweet'])
 





