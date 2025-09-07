from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda

load_dotenv()
prompt = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)
llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    task="text-generation"
)
model = ChatHuggingFace(llm = llm)
parser=StrOutputParser()
joke_gen_chain=RunnableSequence(prompt, model, parser)
def word_Counter(text):
    return len(text.split())

runnable_word_count=RunnableLambda(word_Counter)

parallel_chain= RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_Counter)

}
)

final_chain=RunnableSequence(joke_gen_chain,parallel_chain)
result=final_chain.invoke({'topic':'AI'})

final_result="""{}\n wordcount -{} """.format(result['joke'],result['word_count'])
print(final_result)

