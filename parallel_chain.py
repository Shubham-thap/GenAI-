from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel
load_dotenv()
llm1 = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-20b",
    task="text-generation"
)
model1 = ChatHuggingFace(llm = llm1)
llm2= HuggingFaceEndpoint(
        repo_id="openai/gpt-oss-20b",
    task="text-generation"
)
model2=ChatHuggingFace(llm=llm2)

prompt1= PromptTemplate(
    template='Generate short and simple notes from the following \n{text}',
    input_variables=['text']
)
prompt2=PromptTemplate(
    template='Generate 5 short question answers form the following text \n {text}',
    input_variables='text'
)
prompt3= PromptTemplate(
    template='Merge the provided notes and quix into a single document \n notes->{notes} and quiz -> {quiz}',
    input_variables=['notes','quiz']
)
parser=StrOutputParser()

parallel_chain=RunnableParallel({
    'notes': prompt1 | model1| parser,
    'quiz' : prompt2 | model2 | parser
    }
) 
merge_chain = prompt3| model1|parser

chain= parallel_chain |merge_chain

text= """ A computer is an electronic device that processes information according to a set of instructions, known as programs. It can perform tasks such as storing data, calculating numbers, displaying graphics, and connecting to the internet. Modern computers come in many forms, including desktops, laptops, tablets, and smartphones.

At their core, computers operate using hardware (physical components like the processor, memory, and storage) and software (programs and operating systems). They work by taking input from the user or sensors, processing it, and providing an output, such as displaying information or controlling a device.

Computers have revolutionized communication, education, business, and science. With advances in artificial intelligence and machine learning, they are becoming even more powerful and capable, shaping the future of technology and society.
"""
result=chain.invoke({'text': text })
print(result)

chain.get_graph().print_ascii()

